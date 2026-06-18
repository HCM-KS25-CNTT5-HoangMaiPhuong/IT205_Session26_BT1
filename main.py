"""
================================================================================
(1) PHÂN TÍCH LỖI (CODE REVIEW)
================================================================================
Câu 1: Lỗi AttributeError tại dòng in thông báo xuất trận
- Nguyên nhân: Lớp Warrior kế thừa Character nhưng quên gọi super().__init__().
  Do đó, các thuộc tính name, hp, attack_power không được khởi tạo cấp phát cho Warrior.
- Cú pháp thiếu: super().__init__(name, hp, attack_power)

Câu 2: Cách gọi hàm khởi tạo không dùng super()
- Cú pháp: Character.__init__(self, name, hp, attack_power)
- Cách này không được khuyến khích vì dễ gây lỗi lặp vòng khởi tạo khi hệ thống
  mở rộng sang đa kế thừa (Multiple Inheritance).

Câu 3: Bài toán Toán tử (Operator Overloading)
- Lỗi Exception: Nếu w1 có name, đến dòng if w1 > w2 sẽ văng lỗi:
  TypeError: '>' not supported between instances of 'Warrior' and 'Warrior'
- Lý do: Python không thể tự đoán tiêu chí so sánh giữa 2 đối tượng phức tạp
  bằng dấu '>'. Dấu này sẽ vô tác dụng nếu không định nghĩa trước quy tắc.

Câu 4: Dunder method cần khai báo
- Tên method: __gt__ (viết tắt của Greater Than).
- Hàm này nhận vào 2 tham số: self (đối tượng nằm bên trái toán tử) và
  other (đối tượng nằm bên phải toán tử).

================================================================================
(2) SỬA LỖI (REFACTORING)
================================================================================
"""


# Lớp cha: Nhân vật cơ bản
class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power


# Lớp con: Chiến binh cận chiến
class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        # Yêu cầu 1: Sử dụng super() để kế thừa chính xác tên, máu và sức mạnh cơ bản
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        """Tính tổng sức mạnh chiến đấu"""
        return self.attack_power + self.bonus_armor

    # Yêu cầu 2: Khai báo Dunder method __gt__ (Operator Overloading)
    def __gt__(self, other):
        """Cho phép so sánh w1 > w2 dựa trên tổng sức mạnh chiến đấu"""
        if isinstance(other, Warrior):
            return self.get_total_power() > other.get_total_power()
        return NotImplemented


# --- KỊCH BẢN MATCHMAKING (ĐÃ FIX LỖI) ---

# Tạo 2 đối tượng chiến binh
w1 = Warrior("Arthur", 1000, 150, 50)  # Sức mạnh tổng: 200
w2 = Warrior("Lancelot", 900, 180, 10)  # Sức mạnh tổng: 190

# In thông báo xuất trận
print(f"Chiến binh {w1.name} xuất trận!")

# So sánh sức mạnh bằng toán tử > (Lúc này __gt__ sẽ tự động được gọi)
if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")
