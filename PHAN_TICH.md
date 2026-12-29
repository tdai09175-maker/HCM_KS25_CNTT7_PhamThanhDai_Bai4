# Phan tich va thiet ke: nhap lo ma don Ahamove

## 1. Input / Output

| Chuc nang | Du lieu nhap | Ket qua hop le | Cac bay |
|---|---|---|---|
| 1. Xem cac ma da nhap | Chon `1` | Tung dong `<stt>. <ma>`, sau do `Co <n> ma` | Khong co |
| 2. Kiem tra lo | Chuoi cac ma cach nhau boi dau phay | `Lo <n> ma: khong co ma lap` hoac `Lo <n> ma: ma thu <j> lap lai ma thu <i> (<ma>)` | Lo rong: `Loi: Lo khong co ma nao`; ma sai: `Loi: Ma don khong hop le: <chuoi da nhap>`; khong sua du lieu |
| 3. Nhap lo | Chuoi cac ma cach nhau boi dau phay | `Da nhap <a> ma, bo <b> ma trung`; neu co ma bo: `Ma bi bo: <cac ma, cach nhau boi dau phay va dau cach>` | Lo rong/ma sai: bao loi va khong nhap ma nao; ma da co hoac lap trong lo bi bo theo thu tu gap |
| 4. Tra mot ma | Chuoi mot ma | `Ma <ma> o vi tri <i>` hoac `Chua co ma <ma>` | Ma sai: `Loi: Ma don khong hop le: <chuoi da nhap>` |
| 5. Thoat | Chon `5` | `He thong co <n> ma. Tam biet!` | Lua chon ngoai 1-5: `Lua chon khong hop le, vui long nhap so tu 1 den 5.`; tiep tuc menu |

## 2. Luong chuong trinh

1. Khoi tao `stock` bang `make_stock()`, `known = set(stock)` va `positions` anh xa tung ma sang vi tri tu 1.
2. In menu va doc lua chon.
3. Lua chon 1: duyet `stock`, in chi so va ma.
4. Lua chon 2: doc chuoi, `parse_batch` tach theo dau phay, bo phan tu rong va chuan hoa tung ma. Neu lo rong hoac co ma sai thi bat `ValueError`, in loi va quay lai menu. Neu hop le thi `first_duplicate` tim lan lap dau tien.
5. Lua chon 3: phan tich lo, goi `import_batch` de them cac ma chua gap va bo ma da co trong he thong hoac da gap trong cung lo. Sau do xay lai `positions` vi thu tu cua `stock` da thay doi.
6. Lua chon 4: chuan hoa ma bang `position_of`, tra truc tiep trong `positions`, roi in ket qua.
7. Lua chon 5: in tong so ma hien co va ket thuc. Lua chon sai chi in thong bao va quay lai menu.

Ma gia cua `first_duplicate`:

```text
seen <- tu dien rong
voi index tu 1 den n:
    neu codes[index] co trong seen:
        tra (seen[codes[index]], index)
    nguoc lai:
        seen[codes[index]] <- index
tra None
```

## 3. Cac buoc va luu do cua first_duplicate; chay tay

**Cac buoc:**

- B1: Tao `seen` rong, dung ma lam khoa va vi tri lan dau lam gia tri.
- B2: Duyet `codes` tu trai sang phai, vi tri bat dau tu 1.
- B3: Kiem tra ma co trong `seen` bang tra cuu bang bam.
- B4: Neu co, tra `(vi tri lan dau, vi tri hien tai)` va ket thuc.
- B5: Neu chua co, ghi ma va vi tri vao `seen`, roi tiep tuc.
- B6: Het lo ma khong lap thi tra `None`.

**Luu do:**

```text
[Bat dau]
    |
    v
[seen rong]
    |
    v
[Con ma?] --Khong--> [Tra None] --> [Ket thuc]
    | Co
    v
[Ma trong seen?] --Co--> [Tra (vi tri dau, vi tri hien)] --> [Ket thuc]
    | Khong
    v
[Ghi ma -> vi tri]
    |
    +----->[Con ma?]
```

| Ma thu | Ma | Da gap chua? | Tu dien sau buoc |
|---|---|---|---|
| 1 | AH000201 | Chua | `AH000201: 1` |
| 2 | AH000202 | Chua | `AH000201: 1, AH000202: 2` |
| 3 | AH000203 | Chua | `AH000201: 1, AH000202: 2, AH000203: 3` |
| 4 | AH000202 | Co, luc 2 | Tra `(2, 4)` |
| 5 | AH000201 | Khong xet | Da ket thuc o ma 4 |

Ket qua la ma thu 4 lap lai ma thu 2. Ma thu 5 cung lap ma thu 1 nhung khong duoc bao vi lan lap dau tien da gap o ma 4.

## 4. Ba cau truc du lieu song song

- `stock` la list, luu thu tu nhap thuc te. No tra loi cau hoi “danh sach cac ma theo thu tu” va “vi tri thu i co ma nao”. Ma moi hop le duoc them vao cuoi.
- `known` la tap hop, tra loi nhanh cau hoi “ma nay da xuat hien trong he thong/chinh lo chua?”. Khi nhap, tra `known` truoc; ma moi duoc them vao ca `stock` va `known`.
- `positions` la tu dien anh xa ma -> vi tri tu 1. No tra loi nhanh cau hoi “ma nay dang o vi tri nao?”. Sau khi thay doi `stock`, phai xay lai/cap nhat tu dien.

Ba cau truc phai dong bo: `known == set(stock)` va cac khoa cua `positions` tuong ung voi `stock`, gia tri tuong ung voi chi so trong `stock`. Neu chi cap nhat list, tra trung hoac tra vi tri co the sai.

## 5. So phep so va Big-O

Voi lo co `n` ma, cach cu so tung ma moi voi tat ca ma dung truoc phai thuc hien toi da:

```text
1 + 2 + ... + (n-1) = n(n-1)/2
```

phep so khi khong co ma lap. Voi `n = 200.000`, so phep so ly thuyet toi da la:

```text
200000 * 199999 / 2 = 19.999.900.000
```

| Thao tac | Cach cu | Cach moi | Ghi chu |
|---|---:|---:|---|
| Kiem tra lo | `O(n^2)` | Trung binh `O(n)` | Duyet mot lan, tra bang bam trung binh `O(1)` |
| Nhap lo | `O(n^2)` neu tra trong list | Trung binh `O(n)` | Tra `set` trung binh `O(1)` cho tung ma |
| Tra mot ma | `O(n)` neu duyet list | Trung binh `O(1)` | Tra truc tiep `positions` |

Do phuc tap moi la trung binh cua bang bam. Truong hop xau ly thuyet cua bang bam co the tien toi `O(n)`, nhung cach moi cho phep xu ly 200.000 ma trong gioi han yeu cau.
