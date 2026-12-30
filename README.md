# Challenge 2012 Dataset Audit

Du an nay tai lieu va kiem tra du lieu PhysioNet/CinC Challenge 2012. Du lieu raw va cac tep nhan hoa khong duoc luu tren Git; moi may clone phai tai du lieu va cai dat lai moi truong.

## Yeu cau

- Python 3.10 tro len
- Ket noi Internet
- `requirements.txt` cai pandas cho Dataset Audit va scikit-learn cho Synthetic MVP.
- Da kiem tra audit 4000 RecordID tren Windows voi Python 3.12.10/pandas 3.0.6 va
  Python 3.14.5/pandas 3.1.2.
- Synthetic MVP tests va CLI da chay trong virtual environment sach tren Windows/Python
  3.12.10 voi pandas 3.1.2/scikit-learn 1.10.0; cung da chay tren Python 3.14.5 voi
  scikit-learn 1.9.0.
- Dependency resolver dry-run voi `requirements.txt` hien tai cho Python 3.10/Windows chon
  pandas 2.3.3 va scikit-learn 1.7.2; chua chay truc tiep tren Python 3.10.
- Linux/macOS chua duoc kiem thu. Full clone -> `setup.ps1` da chay truoc khi them
  scikit-learn; sau thay doi, requirements duoc cai trong virtual environment sach va MVP
  chay thanh cong tren Python 3.12.

## Chay tren Windows hoac Linux/macOS

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python src\data\download_challenge2012.py
python src\data\dataset_audit.py
```

Hoac chay mot lenh duy nhat:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\setup.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/data/download_challenge2012.py
python src/data/dataset_audit.py
```

## Dau ra

- `reports/dataset_audit/dataset_audit.md`
- `reports/dataset_audit/dataset_overview.csv`
- `reports/dataset_audit/missingness.csv`
- `reports/dataset_audit/missingness_summary.csv`
- `reports/dataset_audit/mechvent_audit.csv`
- `reports/dataset_audit/dataset_errors.csv`

## Synthetic MVP demo (khong phai ket qua nghien cuu)

Chay demo kiem thu pipeline mo hinh bang chuoi dau hieu sinh ton duoc sinh trong bo nho:

```powershell
python src\demo\synthetic_mvp.py
```

- Du lieu co the tai tao bang seed; target `demo_target` la nhan synthetic, khong phai MechVent, tu vong hay bien co benh nhan.
- Cac phan phoi va xu huong duoc quy dinh minh hoa trong code, khong hieu chinh theo phan phoi benh nhan Challenge 2012/MIMIC-IV.
- Demo tao dac trung theo tung benh nhan, tach train/test theo benh nhan va fit Logistic Regression.
- Lenh tinh metric tren synthetic holdout va ghi vao `reports/synthetic_mvp/synthetic_demo_metrics.json`.
- Cac metric nay phu thuoc hoan toan vao quy tac sinh nhan synthetic; chi minh hoa pipeline, khong do hieu nang tren du lieu benh nhan.
- Khong trich dan ket qua demo nay nhu bang chung ve hieu nang du bao hoac hieu qua lam sang.
- Cai dat them dependency `scikit-learn` tu `requirements.txt`.
- Chay unit test: `python -m unittest discover -s tests`.

## Quy tac khoa hoc

- Khong thay Outcome.
- Khong suy dinh missing value thanh 0.
- Khong chay nhan khong hop le.
- Challenge 2012 chi la dataset audit kiem tra tinh kha thi, khong thay the MIMIC-IV.
- Synthetic MVP chi kiem thu ky thuat va khong lam thay doi ket qua GATE 1.
