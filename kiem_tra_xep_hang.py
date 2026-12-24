def check_ranking(ranking):
    # Kiểm tra bảng (giờ, giá, mã) theo quy tắc giá tăng, cùng giá giờ sớm trước; trả thông báo.
    for k in range(len(ranking) - 1):
        a, b = ranking[k], ranking[k + 1]

        if (a[1], a[0]) > (b[1], b[0]):
            return "Sai ở vị trí %d: %s đứng trước %s" % (k + 1, a[2], b[2])

    return "Đúng thứ tự"
