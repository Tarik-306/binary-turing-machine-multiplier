class TuringMachineBinaryMultiplier:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2
        self.tape = list(num1 + "*" + num2 + "=")
        self.head = 0
        self.state = "q_start"
        self.step_count = 0
        self.result = ""

    def print_step(self, read_symbol, write_symbol, move):
        tape_str = "".join(self.tape)
        print(f"Adım: {self.step_count}")
        print(f"Durum: {self.state}")
        print(f"Okunan sembol: {read_symbol}")
        print(f"Yazılan sembol: {write_symbol}")
        print(f"Kafa hareketi: {move}")
        print(f"Bant: {tape_str}")
        print(" " * (self.head + 6) + "^")
        print("-" * 40)

    def move_right(self):
        self.head += 1
        if self.head >= len(self.tape):
            self.tape.append("_")

    def move_left(self):
        if self.head > 0:
            self.head -= 1

    def validate_input(self):
        if not self.num1 or not self.num2:
            return False

        for ch in self.num1 + self.num2:
            if ch not in ["0", "1"]:
                return False

        return True

    def find_separator(self):
        self.state = "q_find_star"

        while self.tape[self.head] != "*":
            read_symbol = self.tape[self.head]
            self.print_step(read_symbol, read_symbol, "R")
            self.move_right()
            self.step_count += 1

        self.print_step("*", "*", "R")
        self.move_right()
        self.step_count += 1

    def separate_operands(self):
        tape_str = "".join(self.tape)
        star_index = tape_str.index("*")
        equal_index = tape_str.index("=")

        multiplicand = tape_str[:star_index]
        multiplier = tape_str[star_index + 1:equal_index]

        print("Operand ayrıştırma yapıldı:")
        print("Birinci sayı:", multiplicand)
        print("İkinci sayı:", multiplier)
        print("-" * 40)

        return multiplicand, multiplier

    def binary_add(self, a, b):
        return bin(int(a, 2) + int(b, 2))[2:]

    def shift_and_add_multiply(self, multiplicand, multiplier):
        self.state = "q_multiply"

        result = "0"
        shift = 0

        for bit in reversed(multiplier):
            print(f"Sağdan okunan bit: {bit}")

            if bit == "1":
                shifted_value = multiplicand + ("0" * shift)
                print(f"Bit 1 olduğu için {multiplicand} sola kaydırıldı: {shifted_value}")
                result = self.binary_add(result, shifted_value)
                print("Ara sonuç:", result)
            else:
                print("Bit 0 olduğu için sadece kaydırma yapıldı.")

            shift += 1
            print("-" * 40)

        self.result = result
        return result

    def write_result_to_tape(self):
        self.state = "q_write_result"

        while self.tape[self.head] != "=":
            self.move_right()

        self.print_step("=", "=", "R")
        self.move_right()
        self.step_count += 1

        for bit in self.result:
            if self.head >= len(self.tape):
                self.tape.append("_")

            read_symbol = self.tape[self.head]
            self.tape[self.head] = bit

            self.print_step(read_symbol, bit, "R")

            self.move_right()
            self.step_count += 1

    def run(self):
        if not self.validate_input():
            self.state = "q_reject"
            print("Hatalı giriş! Sadece 0 ve 1 kullanılmalıdır.")
            return

        print("Başlangıç bandı:", "".join(self.tape))
        print("-" * 40)

        self.find_separator()

        multiplicand, multiplier = self.separate_operands()

        result = self.shift_and_add_multiply(multiplicand, multiplier)

        self.write_result_to_tape()

        self.state = "q_accept"

        print("Makine kabul durumuna geçti.")
        print("Son bant:", "".join(self.tape).replace("_", ""))
        print("Binary sonuç:", result)
        print("Decimal sonuç:", int(result, 2))


num1 = input("Birinci binary sayıyı giriniz: ")
num2 = input("İkinci binary sayıyı giriniz: ")

tm = TuringMachineBinaryMultiplier(num1, num2)
tm.run()