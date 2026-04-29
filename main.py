import time
import random

class HeatingSystem:
    def __init__(self, curr_temp, target_temp):
        self.target_temp = target_temp
        self.current_temp = curr_temp # Текущая температура в комнате
        
        # Коэффициенты ПИД-регулятора (настраиваются под реальную систему)
        self.Kp = 2.0  # Пропорциональный коэффициент
        self.Ki = 0.5  # Интегральный коэффициент
        self.Kd = 0.1  # Дифференциальный коэффициент
        
        self.integral = 0
        self.last_error = 0

    def read_sensor(self):
        """Имитация датчика температуры"""
        # Добавляем небольшой случайный шум, чтобы имитировать реальность
        noise = random.uniform(-0.1, 0.1)
        return round(self.current_temp + noise, 2)

    def calculate_valve_adjustment(self, current_temp):
        """ПИД-алгоритм расчета изменения подачи воды"""
        error = self.target_temp - current_temp
        
        # Пропорциональная часть
        p_out = self.Kp * error
        
        # Интегральная часть (учитывает накопленную ошибку)
        self.integral += error
        i_out = self.Ki * self.integral
        
        # Дифференциальная часть (учитывает скорость изменения)
        derivative = error - self.last_error
        d_out = self.Kd * derivative
        
        # Итоговая регулировка (на сколько открыть/закрыть клапан)
        output = p_out + i_out + d_out
        self.last_error = error
        
        # Ограничиваем регулировку (клапан не может открыться больше 100% или закрыться)
        return max(-100, min(100, output))

    def update_room_temp(self, adjustment):
        """Имитация изменения температуры в комнате"""
        # Чем больше подача воды (adjustment), тем быстрее растет температура
        # Если adjustment отрицательный, батареи остывают
        self.current_temp += (adjustment * 0.05) 
        # Естественное остывание комнаты (-0.1 градус)
        self.current_temp -= 0.1

    def run(self):
        print(f"--- Система запущена. Цель: {self.target_temp}°C ---")
        try:
            while True:
                temp = self.read_sensor()
                adjustment = self.calculate_valve_adjustment(temp)
                
                print(f"Т. в комнате: {temp}°C | "
                      f"Подача воды: {'+' if adjustment > 0 else ''}{adjustment:.2f}%")
                
                self.update_room_temp(adjustment)
                
                # Задержка (в реальности - раз в минуту или чаще)
                time.sleep(1)
        except KeyboardInterrupt:
            print("\nСистема остановлена.")

# --- Запуск ---
if __name__ == "__main__":
    print("Добро пожаловать в Систему Температура Умного дома!")
    #Установка требуемой температуры
    prompt = f"Введите текущую  температуру (считывается с датчиков): "
    curr_temp = int(input(prompt))
    prompt = f"Введите желаемую комфортную температуру: "
    desired_temperature = int(input(prompt))
    system = HeatingSystem(curr_temp, desired_temperature)
    system.run()
