# deployment_diagram_fixed.py
from diagrams import Diagram, Cluster, Edge
from diagrams.onprem.client import Client, Users
from diagrams.onprem.compute import Server
from diagrams.generic.device import Mobile, Tablet
from diagrams.generic.network import Firewall
from diagrams.aws.compute import EC2, EC2Instance
from diagrams.aws.storage import S3
from diagrams.aws.network import Route53
from diagrams.gcp.compute import ComputeEngine
from diagrams.azure.compute import VMLinux
from diagrams.custom import Custom

# Конфигурация
graph_attr = {
    "fontsize": "16",
    "bgcolor": "white",
    "rankdir": "TB",
    "splines": "ortho"
}

with Diagram("Deployment-диаграмма IoT системы\n(Край-Туман-Облако)", 
             show=False, 
             filename="iot_deployment_diagram",
             direction="TB",
             graph_attr=graph_attr,
             outformat="png"):
    
    # Облачный уровень (Cloud)
    with Cluster("Облачный уровень (Cloud)", graph_attr={"bgcolor": "lightblue", "style": "rounded"}):
        cloud_servers = EC2("Облачный сервер\nAWS EC2 t3.xlarge")
        cloud_db = S3("Хранилище данных\nAWS S3")
        cloud_api = Route53("API Gateway")
        
        # Связи на облачном уровне
        cloud_api >> cloud_servers
        cloud_servers >> cloud_db
    
    # Fog-уровень (Туманные вычисления)
    with Cluster("Fog-уровень (Туманные вычисления)", graph_attr={"bgcolor": "lightgreen", "style": "rounded"}):
        
        # Fog-узел 1
        with Cluster("Fog-узел 1\nIntel NUC", graph_attr={"bgcolor": "palegreen"}):
            fog1_gateway = Custom("Шлюз", "./router_icon.png")  # Можно заменить на другую иконку
            fog1_processor = ComputeEngine("Процессор\nDocker")
            fog1_storage = Server("Локальное хранилище")
            
            fog1_gateway >> fog1_processor >> fog1_storage
        
        # Fog-узел 2
        with Cluster("Fog-узел 2\nRaspberry Pi 4", graph_attr={"bgcolor": "palegreen"}):
            fog2_gateway = Firewall("Коммутатор")
            fog2_processor = VMLinux("Процессор\nPython 3.9")
            fog2_cache = Server("Кэш-память")
            
            fog2_gateway >> fog2_processor >> fog2_cache
        
        # Fog-узел 3
        with Cluster("Fog-узел 3\nIndustrial PC", graph_attr={"bgcolor": "palegreen"}):
            fog3_gateway = Custom("Фаервол", "./firewall_icon.png")
            fog3_processor = EC2Instance("Процессор\nKubernetes")
            fog3_buffer = Server("Буфер данных")
            
            fog3_gateway >> fog3_processor >> fog3_buffer
    
    # Краевой уровень (Edge)
    with Cluster("Краевой уровень (Edge)", graph_attr={"bgcolor": "lightyellow", "style": "rounded"}):
        
        # Краевое устройство 1 (Датчик температуры)
        edge1_sensor = Tablet("Датчик температуры\nСенсор DHT22")
        edge1_gateway = Mobile("Шлюз ZigBee")
        edge1_sensor >> Edge(label="ZigBee", color="blue") >> edge1_gateway
        
        # Краевое устройство 2 (Датчик движения)
        edge2_sensor = Client("Датчик движения\nPIR Сенсор")
        edge2_gateway = Mobile("Шлюз Bluetooth")
        edge2_sensor >> Edge(label="Bluetooth LE", color="green") >> edge2_gateway
        
        # Краевое устройство 3 (Камера)
        edge3_sensor = Users("Камера наблюдения\nIP-камера")
        edge3_gateway = Client("Wi-Fi роутер")
        edge3_sensor >> Edge(label="Wi-Fi 802.11ac", color="red") >> edge3_gateway
    
    # Пользовательский интерфейс
    with Cluster("Пользовательский интерфейс", graph_attr={"bgcolor": "lavender"}):
        web_app = Client("Веб-приложение")
        mobile_app = Mobile("Мобильное приложение")
        admin_panel = Tablet("Панель администратора")
    
    # Связи между уровнями
    # Edge -> Fog соединения
    edge1_gateway >> Edge(label="TCP/IP\n10.0.1.0/24", color="blue") >> fog1_gateway
    edge2_gateway >> Edge(label="TCP/IP\n10.0.2.0/24", color="green") >> fog2_gateway
    edge3_gateway >> Edge(label="TCP/IP\n10.0.3.0/24", color="red") >> fog3_gateway
    
    # Fog -> Cloud соединения
    fog1_processor >> Edge(label="HTTPS/SSL\nAWS Direct Connect", color="darkblue", style="dashed") >> cloud_api
    fog2_processor >> Edge(label="MQTT over TLS", color="darkgreen", style="dashed") >> cloud_api
    fog3_processor >> Edge(label="gRPC\nVPN Tunnel", color="darkred", style="dashed") >> cloud_api
    
    # Fog <-> Fog соединения (межузловая связь)
    fog1_processor - Edge(label="Ethernet\n1 Gbps", color="purple", style="bold") - fog2_processor
    fog2_processor - Edge(label="Ethernet\n1 Gbps", color="purple", style="bold") - fog3_processor
    
    # Cloud -> UI соединения
    cloud_api >> Edge(label="REST API\nJSON", color="orange") >> web_app
    cloud_api >> Edge(label="WebSocket", color="orange") >> mobile_app
    cloud_api >> Edge(label="SSH Tunnel", color="orange") >> admin_panel

print("✓ Deployment-диаграмма сохранена как 'iot_deployment_diagram.png'")
print("✓ Архитектура: 3 Edge → 3 Fog → 1 Cloud")