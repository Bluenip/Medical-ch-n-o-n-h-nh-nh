import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

DATA_DIR = "data"
CASE_IDS = [66, 1, 4]


def load_case(case_id):
    raw = pd.read_csv(f"{DATA_DIR}/case_{case_id}.csv")
    total_s = int(raw["time_s"].max())
    nonnull_map = int(raw["MAP"].notna().sum())

    # Lọc các giá trị huyết áp lỗi đo (< 20 hoặc > 200 mmHg)
    bad = (raw["MAP"] < 20) | (raw["MAP"] > 200)
    n_bad = int(bad.sum())
    raw.loc[bad, "MAP"] = np.nan

    # Gom theo phút bằng trung vị để giảm nhiễu tức thời
    raw["minute"] = raw["time_s"] // 60
    df = raw.groupby("minute")[["MAP", "HR", "SPO2"]].median()
    valid_idx = df["MAP"].dropna().index
    df = df.reindex(range(int(valid_idx.min()), int(valid_idx.max()) + 1))

    # Tạo nhãn cho tầm dự báo 5 phút tới
    df["y_map_5m"] = df["MAP"].shift(-5)
    df["y_ioh_5m"] = df["MAP"].rolling(5).apply(lambda x: (x < 65).any()).shift(-5)
    df["dMAP"] = df["MAP"].diff()
    df["std_10m"] = df["MAP"].rolling(10).std()

    info = {
        "case": case_id,
        "hours": total_s / 3600,
        "nonnull_map": nonnull_map,
        "artefacts": n_bad,
        "artefact_pct": 100.0 * n_bad / nonnull_map,
        "valid_min": int(df["MAP"].notna().sum()),
        "missing_min": int(df["MAP"].isna().sum()),
        "median_map": float(df["MAP"].dropna().median()),
        "median_map_trim10": float(df["MAP"].dropna().iloc[10:-10].median()),
        "ioh_min": int((df["MAP"].dropna() < 65).sum()),
    }
    return df, info


def summarize_cases(cases):
    rows = []
    total_pos, total_rec = 0, 0
    for cid, (df, info) in cases.items():
        reg = df.dropna(subset=["MAP", "y_map_5m"])
        naive_mae = float((reg["MAP"] - reg["y_map_5m"]).abs().mean())

        valid = df.dropna(subset=["MAP", "y_map_5m", "y_ioh_5m"])
        pos = valid[valid["y_ioh_5m"] == 1]
        rec = pos[pos["y_map_5m"] >= 65]
        ge75 = valid[valid["MAP"] >= 75]
        ge75_pos = int((ge75["y_ioh_5m"] == 1).sum())

        total_pos += len(pos)
        total_rec += len(rec)
        rows.append({
            "case": cid,
            "gio": round(info["hours"], 1),
            "nhieu_loc": f"{info['artefacts']} ({info['artefact_pct']:.1f}%)",
            "phut_hop_le": info["valid_min"],
            "phut_thieu": info["missing_min"],
            "map_trung_vi": info["median_map"],
            "map_trim10": info["median_map_trim10"],
            "phut_duoi_65": f"{info['ioh_min']} ({100 * info['ioh_min'] / info['valid_min']:.1f}%)",
            "cua_so_duong": f"{len(pos)}/{len(valid)}",
            "ge75_duong": f"{ge75_pos}/{len(ge75)}",
            "naive_mae": round(naive_mae, 2),
        })
    return pd.DataFrame(rows), total_pos, total_rec


def plot_fig1(cases, out_path="fig1_vitaldb.png"):
    fig, axes = plt.subplots(2, 1, figsize=(9.5, 5.2), dpi=220)

    for cid in CASE_IDS:
        df, _ = cases[cid]
        axes[0].plot(df.index, df["MAP"], label=f"Case {cid}", linewidth=1.3)
    axes[0].axhline(65, color="tab:red", linestyle="--", linewidth=1.1, label="Ngưỡng 65 mmHg")
    axes[0].set_xlim(0, 350)
    axes[0].set_ylim(20, 200)
    axes[0].set_title("MAP trung vị theo phút của 3 ca (VitalDB)")
    axes[0].set_xlabel("Thời gian (phút)")
    axes[0].set_ylabel("MAP (mmHg)")
    axes[0].grid(True, alpha=0.3)
    axes[0].legend(loc="upper right", ncol=2, fontsize=8.5)

    c1 = cases[1][0].loc[135:160]
    axes[1].plot(c1.index, c1["MAP"], marker="o", markersize=4, linewidth=1.4, label="Case 1 (MAP)")
    axes[1].axhline(65, color="tab:red", linestyle="--", linewidth=1.1, label="Ngưỡng 65 mmHg")
    axes[1].axvline(148, color="tab:gray", linestyle=":", linewidth=1.3, label="t = 148 (MAP = 95)")
    axes[1].set_xlim(135, 160)
    axes[1].set_ylim(50, 120)
    axes[1].set_title("Case 1 phóng to (phút 135 - 160)")
    axes[1].set_xlabel("Thời gian (phút)")
    axes[1].set_ylabel("MAP (mmHg)")
    axes[1].grid(True, alpha=0.3)
    axes[1].legend(loc="lower left", fontsize=8.5)

    plt.tight_layout()
    plt.savefig(out_path, dpi=220)
    plt.close(fig)


if __name__ == "__main__":
    cases = {cid: load_case(cid) for cid in CASE_IDS}
    summary, total_pos, total_rec = summarize_cases(cases)
    print(summary.to_string(index=False))

    tot_nn = sum(info["nonnull_map"] for _, info in cases.values())
    tot_bad = sum(info["artefacts"] for _, info in cases.values())
    tot_min = sum(info["valid_min"] for _, info in cases.values())
    tot_ioh = sum(info["ioh_min"] for _, info in cases.values())
    print(f"\nTổng 3 ca: {tot_bad}/{tot_nn} mẫu nhiễu ({100*tot_bad/tot_nn:.1f}%), "
          f"{tot_ioh}/{tot_min} phút < 65 ({100*tot_ioh/tot_min:.1f}%).")
    print(f"Cửa sổ dương tính hồi phục >= 65 tại t+5: {total_rec}/{total_pos} "
          f"({100*total_rec/total_pos:.1f}%).")

    print("\nCase 1 (phút 145 - 154):")
    cols = ["MAP", "dMAP", "std_10m", "y_map_5m", "y_ioh_5m"]
    print(cases[1][0].loc[145:154, cols].round(1).to_string())

    plot_fig1(cases)
    print("\nĐã lưu fig1_vitaldb.png")
