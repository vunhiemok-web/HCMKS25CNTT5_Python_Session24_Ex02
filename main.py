# Hệ thống Thẻ thành viên Rikkei Coffee
class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = points  # Lỗ hổng 1: Thuộc tính public, không có kiểm duyệt

    def add_points(self, amount):
        self.__points += amount

    @property
    def points(self):
        return self.__points
    
    @points.setter
    def points(self, value):

        if not isinstance(value, int):
            raise TypeError("Dữ liệu điểm không hợp lệ!")

        if value < 0:
            raise ValueError("Dữ liệu điểm không hợp lệ!")

        self.__points = value
    
    
    
    # Lỗ hổng 2: Hàm tiện ích nhưng lại bị ép phải dùng 'self'
    @staticmethod
    def is_eligible_for_voucher( bill_amount):
        return bill_amount >= 200000

# --- KỊCH BẢN THAO TÁC LỖI CỦA THU NGÂN ---

card1 = MemberCard("Le Van C", 100)

# 1. Thu ngân gõ nhầm, gán điểm thành số âm hoặc chuỗi
card1.points = -50 
# card1.points = "một trăm" (Sẽ gây crash hệ thống nếu chạy)

# 2. Thu ngân muốn kiểm tra nhanh một hóa đơn 250k có được tặng voucher không
# Phải gọi qua object card1 (rất vô lý vì hóa đơn này của một khách vãng lai)
result = card1.is_eligible_for_voucher(250000) 

# Nếu thu ngân cố tình gọi trực tiếp từ Class sẽ bị lỗi TypeError:
# MemberCard.is_eligible_for_voucher(250000) 

print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}")
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")

# Câu 1:
# Nếu points là thuộc tính public:
# card1.points = -50
# card1.points = "một trăm"

# thì bất kỳ ai cũng có thể gán giá trị không hợp lệ.
# Điều này gây ra 2 hậu quả:

# 1. Mất tính toàn vẹn dữ liệu (Data Integrity)
# Ví dụ:card1.points = -50
# Số điểm tích lũy âm là vô nghĩa trong nghiệp vụ.

# card1.points = "một trăm"
# Điểm lại là chuỗi thay vì số.
# Dữ liệu trong hệ thống trở nên sai lệch.

# 2. Làm crash chương trình khi tính toán

# Ví dụ:
# card1.points = "một trăm"
# card1.add_points(20)

# Lúc này:
# self.points += amount sẽ thành:"một trăm" + 20

# Python báo:
# TypeError:can only concatenate str (not "int") to str
# => Chương trình có thể bị crash.

