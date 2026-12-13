"""Kiểm tra dấu ngoặc trong mẫu tin nhắn gửi khách hàng Tiki."""
def matches(open_ch, close_ch):
    # True nếu dấu mở open_ch và dấu đóng close_ch là một cặp: (), [] hoặc {}.
    if open_ch == "(" and close_ch == ")":
        return True 
    if open_ch == "[" and close_ch == "]":
        return True 
    if open_ch == "{" and close_ch == "}":
        return True 

    return False
    # return open_ch in "([{" and close_ch in ")]}"


def is_balanced(template):
    # True nếu mọi dấu ngoặc trong mẫu tin nhắn mở, đóng đúng cặp và đúng thứ tự lồng nhau.
    stack = []
    for ch in template:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack:
                return False
            top = stack.pop()
            if not matches(top, ch):
                return False

    if len(stack) != 0:
        return False
    
    return True

# print(is_balanced("{ma_giam]"))


if __name__ == "__main__":
    templates = [
        "Chào {ten}, đơn [{ma_don}] đã giao (dự kiến {ngay}).",
        "Mã {ma_giam] giảm 10%",
        "Đơn (dự kiến {ngay}",
        "Hoàn tiền) cho đơn {ma_don}",
        "Không có ngoặc",
    ]
    for t in templates:
        print("Hợp lệ" if is_balanced(t) else "Sai ngoặc", "|", t)
