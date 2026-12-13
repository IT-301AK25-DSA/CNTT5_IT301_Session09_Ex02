# Phân tích lỗi: kiểm tra dấu ngoặc trong mẫu tin nhắn

## 1. matches của mã hiện tại; viết lại

Mã cũ:

```python
def matches(open_ch, close_ch):
    return open_ch in "([{" and close_ch in ")]}"
```

`matches("{", "]")` trả **`True`**. Hàm chỉ kiểm tra "dấu mở thuộc nhóm mở" và "dấu đóng thuộc nhóm đóng", chứ không kiểm tra hai dấu có **cùng một cặp** hay không. Vì vậy `{` với `]`, `[` với `)`, `(` với `}`… đều bị coi là hợp lệ — đây chính là nguyên nhân mẫu `Mã {ma_giam] giảm 10%` lọt qua kiểm tra.

Viết lại chỉ cho đúng ba cặp trả `True`:

```python
def matches(open_ch, close_ch):
    return (open_ch == "(" and close_ch == ")") or \
           (open_ch == "[" and close_ch == "]") or \
           (open_ch == "{" and close_ch == "}")
```

Có thể viết gọn bằng ánh xạ cặp, nhưng bản ba nhánh `if` trong `mau_tin.py` là rõ ràng nhất:

```python
def matches(open_ch, close_ch):
    pairs = {"(": ")", "[": "]", "{": "}"}
    return pairs.get(open_ch) == close_ch
```

## 2. Chạy tay mẫu thiếu dấu đóng

Chuỗi: `Đơn (dự kiến {ngay}` — mã **cũ** (không kiểm tra ngăn xếp lúc hết chuỗi).

| Ký tự | Ngăn xếp sau ký tự |
|---|---|
| `(` | `['(']` |
| `{` | `['(', '{']` |
| `}` | `['(']` (pop `{`, `matches('{', '}')` → đúng) |

Hết chuỗi, ngăn xếp **còn `['(']`** nhưng hàm cũ không kiểm tra, nên trả **`True`** — sai. Mẫu bị báo "Hợp lệ" dù thiếu dấu `)`.

Bản sửa thêm bước kiểm tra cuối vòng lặp:

```python
if len(stack) != 0:
    return False
return True
```

Lúc này trả `False` → in "Sai ngoặc", đúng yêu cầu.

## 3. Chạy tay mẫu đóng thừa; cách sửa

Chuỗi: `Hoàn tiền) cho đơn {ma_don}`

| Ký tự | Ngăn xếp sau ký tự |
|---|---|
| `)` | `stack.pop()` trên ngăn xếp **rỗng** → lỗi ngay tại đây |

Dòng gây lỗi là:

```python
top = stack.pop()
```

vì mã cũ gọi `pop()` mà không kiểm tra ngăn xếp có phần tử hay không. Khi gặp dấu đóng đầu tiên, `stack` rỗng nên Python ném `IndexError: pop from empty list`. Lỗi này làm **dừng cả chương trình**, nên mẫu cuối `"Không có ngoặc"` không được kiểm và có thể bị gửi đi mà chưa ai xem.

Cách sửa: kiểm tra rỗng trước khi `pop`.

```python
elif ch in ")]}":
    if not stack:
        return False      # đóng thừa
    top = stack.pop()
    if not matches(top, ch):
        return False      # lệch cặp
```

Hàm trả `False` thay vì ném ngoại lệ, nhờ vậy vòng lặp ngoài vẫn kiểm tiếp các mẫu còn lại.

## 4. Ba kiểu sai và ba dòng xử lý

| Kiểu sai | Dòng xử lý |
|---|---|
| Lệch cặp (`{ma_giam]`, `([)]`) | `if not matches(top, ch): return False` — dấu mở vừa `pop` không cùng cặp với dấu đóng |
| Đóng thừa (`Hoàn tiền)…`, `)(`) | `if not stack: return False` — gặp dấu đóng khi ngăn xếp rỗng |
| Mở thừa (`Đơn (dự kiến {ngay}`) | `if len(stack) != 0: return False` — hết chuỗi mà ngăn xếp còn dấu mở chưa đóng |

## 5. Số lần push, pop; Big-O

Với mẫu dài `n` ký tự:

- Mỗi ký tự được duyệt đúng một lần.
- Một ký tự mở → **nhiều nhất 1 lần `push`**; một ký tự đóng → **nhiều nhất 1 lần `pop`**.
- Tổng số lần `push` ≤ `n`, tổng số lần `pop` ≤ `n`; cộng lại ≤ `2n`, và thực tế chỉ những ký tự ngoặc mới đụng tới ngăn xếp nên thường ít hơn nhiều.

Độ phức tạp:

- **Thời gian: `O(n)`** — mỗi ký tự xử lý hằng số thao tác.
- **Bộ nhớ phụ: `O(n)`** trong trường hợp xấu nhất (chuỗi toàn dấu mở, ví dụ `((((...`), vì ngăn xếp phải giữ cả `n` dấu. Trường hợp cân bằng bình thường ngăn xếp chỉ sâu bằng mức lồng lớn nhất.

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| `""` (chuỗi rỗng) | `True` | `True` ✓ |
| `"([)]"` | `False` (lệch cặp/lồng sai thứ tự) | `False` ✓ |
| `")("` | `False` (đóng thừa rồi mở thừa) | `False` ✓ |
| `"{[()]}"` (lồng sâu ba tầng) | `True` | `True` ✓ |
| `"{[("` (chỉ có dấu mở) | `False` (mở thừa) | `False` ✓ |

Ghi chú cho `"([)]"`: ngăn xếp `(`, `( [`; gặp `)` → pop `[`, `matches('[', ')')` sai → `False`. Còn `")("`: gặp `)` khi ngăn xếp rỗng → `False`.

## 7. Vì sao chỉ đếm số dấu mở/đóng là sai

Đồng nghiệp đề xuất: đếm số dấu mở và số dấu đóng, bằng nhau thì hợp lệ. Cách này bỏ qua **thứ tự lồng** nên sai với mẫu:

```plaintext
([)]
```

Có 2 dấu mở và 2 dấu đóng (bằng nhau) nhưng đóng `)` đang đóng cho `[` — sai cặp và sai thứ tự lồng. Một ví dụ khác là `)(`: số mở = số đóng = 1 nhưng dấu đóng đứng trước dấu mở, không thể hợp lệ.

Muốn kiểm tra đúng phải dùng **ngăn xếp** để biết dấu mở nào đang chờ và đóng theo đúng thứ tự LIFO.

## Kết luận

- Lỗi gốc gồm ba điểm: `matches` so nhóm thay vì so cặp, thiếu kiểm tra ngăn xếp lúc hết chuỗi, và `pop()` không kiểm tra rỗng gây `IndexError` làm sập cả lô kiểm tra.
- Bản sửa giữ nguyên tên hàm/tham số, chỉ thêm ba điều kiện tương ứng ba kiểu sai.
- `python mau_tin.py` in đúng 5 dòng kết quả yêu cầu; `pytest -q` xanh 4/4 test.
