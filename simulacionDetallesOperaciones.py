from datetime import datetime, timedelta
import random

def simular_detallesOperacion(numerodetallesOperacion):
    
    #Semilla de datos
    id_detallesOperacion=["Ingenieria de Sistemas","Contador","Diseñador","Economista","Administracion de Empresas"]

    listaIdPrograma=["AM123","AM124","AM125","AM126","AM127"]

    fechaInicial=datetime(1971,2,4)

    servicios = []

    for i in range(numerodetallesOperacion):
        fechaSimulada=fechaInicial + timedelta(days=random.randint(0,60))
        servicio={
            "id_programa":random.choice(listaIdPrograma),
            "costo_semestre":random.randint(3500000,5000000),
            "modalidad":random.choice(["presencial","virtual","hibrida"]),
            "jornada":random.choice(["diurna","nocturna"]),
            "fechaActualización":fechaSimulada.strftime("%Y/%m/%d"),
            "estudiantes_activos":random.randint(100,500),
            "id_detallesOperacion":random.choice(id_detallesOperacion)
        }

        servicios.append(servicio)
    
    return servicios