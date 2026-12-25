from pathlib import Path
import numpy as np
import pandas as pd

def xep_loai(diem_tb: float) -> str:
    if diem_tb is None or np.isnan(diem_tb): 
        return "Chưa có điểm"
    if diem_tb >= 8.5:
        return "Giỏi"
    if diem_tb >= 7.0:
        return "Khá"
    if diem_tb >= 5.0:
        return "Trung bình"
    return "Yếu"

def nhap_ten_sinh_vien() -> str: 
    while True: 
        ten = input("Nhập tên sinh viên mới: ").strip() 
        if ten: 
            return ten 
        print("Tên không được để trống.")

def nhap_danh_sach_diem() -> list[float]:
    while True:
        raw = input("Nhập các điểm (0-10, cách nhau bằng dấu phẩy): ").strip()
        if not raw:
            print("Vui lòng nhập ít nhất một đầu điểm.")
            continue

        parts = [p.strip() for p in raw.split(",")]
        diem_list: list[float] = []
        hop_le = True

        for p in parts:
            if not p:
                print("Có vị trí điểm bị trống, vui lòng nhập lại.")
                hop_le = False
                break
            try:
                diem = float(p)
            except ValueError:
                print(f"Giá trị '{p}' không phải số hợp lệ.")
                hop_le = False
                break

            if not (0.0 <= diem <= 10.0):
                print(f"Điểm {diem} phải nằm trong khoảng 0 đến 10.")
                hop_le = False
                break

            diem_list.append(diem)

        if hop_le:
            return diem_list

def xay_dung_bang_diem(danh_sach_sv: list[dict]) -> pd.DataFrame:
    rows = []
    for sv in danh_sach_sv:
        arr = np.asarray(sv["diem"], dtype=float)
        if arr.size == 0: 
            tb_lam_tron = np.nan 
        else: 
            tb_lam_tron = round(float(np.mean(arr)), 2)

        rows.append(
            {
                "ma": sv["ma"],
                "ten": sv["ten"],
                "diem_tb": tb_lam_tron,
                "xep_loai": xep_loai(tb_lam_tron),
            }
        )
    return pd.DataFrame(rows, columns=["ma", "ten", "diem_tb", "xep_loai"])

def main() -> None:
    danh_sach_sv = [
        {"ma": "SV01", "ten": "An", "diem": [8.5, 9.0, 8.0]},
        {"ma": "SV02", "ten": "Bình", "diem": [7.5, 7.0, 8.5]},
    ]

    ten_moi = nhap_ten_sinh_vien()
    diem_moi_list = nhap_danh_sach_diem()
    danh_sach_sv.append(
        {
            "ma": f"SV{len(danh_sach_sv) + 1:02d}",
            "ten": ten_moi,
            "diem": diem_moi_list,
        }
    )

    df = xay_dung_bang_diem(danh_sach_sv)
    diem_arr = df["diem_tb"].to_numpy(dtype=float)

    print("\n--- BẢNG ĐIỂM (PANDAS) ---")
    print(df.to_string(index=False))

    print("\n--- THỐNG KÊ (NUMPY & PANDAS) ---")
    print(
        f"Trung bình lớp: {np.mean(diem_arr):.2f} | "
        f"Cao nhất: {np.max(diem_arr):.2f} | "
        f"Thấp nhất: {np.min(diem_arr):.2f}"
    )
    print(df["xep_loai"].value_counts().to_string())

    out_dir = Path("demo_output")
    out_dir.mkdir(parents=True, exist_ok=True)
    csv_path = out_dir / "bang_diem.csv"
    df.to_csv(csv_path, index=False, encoding="utf-8-sig")
    print(f"\nĐã lưu: {csv_path}")


if __name__ == "__main__":
    main()
