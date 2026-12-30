# Challenge 2012 Dataset Audit

Du an nay tai lieu va kiem tra du lieu PhysioNet/CinC Challenge 2012. Du lieu raw va cac tep nhan hoa khong duoc luu tren Git; moi may clone phai tai du lieu va cai dat lai moi truong.

## Yeu cau

- Python 3.10 tro len
- Ket noi Internet
- `requirements.txt` chi cai pandas, la thu vien ben ngoai duy nhat can cho Dataset Audit.
  Pip se chon phien ban pandas phu hop voi phien ban Python tren may.
- Da kiem tra audit 4000 RecordID tren Windows voi Python 3.12.10/pandas 3.0.6 va
  Python 3.14.5/pandas 3.1.2. Cac lenh Linux/macOS duoc huong dan nhung chua duoc
  kiem tra tren cac he dieu hanh do.
- Pip dependency resolver dry-run cho Python 3.10 tren Windows chon pandas 2.3.3 phu hop;
  chua chay audit thuc te bang Python 3.10.
- Quy trinh day du `git clone` -> `setup.ps1` da chay thanh cong tren Windows/Python 3.12.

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

## Quy tac khoa hoc

- Khong thay Outcome.
- Khong suy dinh missing value thanh 0.
- Khong chay nhan khong hop le.
- Challenge 2012 chi la dataset audit kiem tra tinh kha thi, khong thay the MIMIC-IV.
