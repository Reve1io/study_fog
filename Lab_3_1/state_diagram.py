# state_diagram_fixed.py
from diagrams import Diagram, Cluster, Edge
from diagrams.generic.place import Datacenter
from diagrams.onprem.compute import Server
from diagrams.aws.compute import EC2
from diagrams.gcp.compute import ComputeEngine
from diagrams.custom import Custom

# Функция для создания кастомных иконок состояний
def create_state_icon(label, symbol):
    return Custom(label, f"./{symbol}.png")

with Diagram("State-диаграмма Fog-узла\n(Цикл обработки данных)", 
             show=False, 
             filename="fog_state_diagram",
             direction="LR",
             outformat="png"):
    
    # Начальное состояние
    start = EC2("Старт системы")
    
    # Основной цикл состояний
    with Cluster("Основной рабочий цикл", graph_attr={"bgcolor": "lightcyan", "style": "rounded"}):
        
        # Состояние 1: Ожидание
        waiting_state = Server("⏳ Режим ожидания\n• Мониторинг сети\n• Проверка ресурсов")
        
        # Состояние 2: Получение задачи
        receiving_state = Server("📥 Получение задачи\n• Чтение данных с Edge\n• Валидация пакета")
        
        # Состояние 3: Обработка
        with Cluster("Обработка данных", graph_attr={"bgcolor": "lightyellow"}):
            processing_state = ComputeEngine("⚙️ Обработка задачи")
            
            # Подпроцессы обработки
            preprocessing = Server("Предобработка")
            analysis = Server("Анализ")
            postprocessing = Server("Форматирование")
            
            preprocessing >> analysis >> postprocessing
        
        # Состояние 4: Передача результата
        sending_state = Server("📤 Передача результата\n• Формирование ответа\n• Отправка в Cloud")
        
        # Проверка нагрузки
        load_check = EC2("Проверка нагрузки")
    
    # Состояние перегрузки
    with Cluster("Состояние перегрузки", graph_attr={"bgcolor": "lightcoral", "style": "rounded"}):
        overload_state = Server("⚠️ Режим перегрузки\n• Приоритизация задач")
        
        # Восстановление
        recovery_state = Server("🔄 Восстановление\n• Мониторинг метрик")
    
    # Состояние ошибки
    error_state = Server("❌ Критическая ошибка\n• Аварийное логирование")
    
    # Конечное состояние
    shutdown = EC2("Штатное выключение")
    
    # Связи между состояниями (основной поток)
    start >> Edge(label="Инициализация") >> waiting_state
    
    waiting_state >> Edge(label="Таймер опроса\n(каждые 100мс)") >> receiving_state
    
    # Основной поток
    receiving_state >> Edge(label="Буфер заполнен") >> processing_state
    processing_state >> Edge(label="Обработка завершена") >> sending_state
    sending_state >> Edge(label="Результат отправлен") >> load_check
    
    # Поток перегрузки
    load_check >> Edge(label="ДА\nПерегрузка", color="red") >> overload_state
    overload_state >> Edge(label="Мониторинг", style="dashed") >> recovery_state
    recovery_state >> Edge(label="ДА\nВосстановлено", color="blue") >> waiting_state
    
    # Поток нормальной работы
    load_check >> Edge(label="НЕТ\nНорма", color="green") >> waiting_state
    
    # Поток ошибки
    waiting_state >> Edge(label="Критическая\nошибка", color="red", style="dashed") >> error_state
    receiving_state >> Edge(label="Ошибка\nчтения", color="red", style="dashed") >> error_state
    processing_state >> Edge(label="Сбой\nобработки", color="red", style="dashed") >> error_state
    sending_state >> Edge(label="Ошибка\nотправки", color="red", style="dashed") >> error_state
    
    error_state >> Edge(label="Попытка\nвосстановления") >> recovery_state
    
    # Поток выключения
    waiting_state >> Edge(label="Команда\nвыключения", color="black") >> shutdown

print("✓ State-диаграмма сохранена как 'fog_state_diagram.png'")
print("✓ Состояния: Ожидание → Получение → Обработка → Передача → Проверка")