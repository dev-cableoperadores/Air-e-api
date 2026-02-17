# Constantes para el proyecto Air-e API

# Paginacion personalizada para la API, con un límite por defecto de 50 elementos por página y parámetros de consulta personalizados
from rest_framework.pagination import LimitOffsetPagination
class CustomLimitOffsetPagination(LimitOffsetPagination):
    default_limit = 50 # Por defecto 5 elementos por página (cambiado de 20)
    #max_limit = 50     # Límite máximo que el cliente puede solicitar
    limit_query_param = 'tamaño' # Cambia el nombre del parámetro de consulta (ej. ?offset=0&tamaño=15)
    offset_query_param = 'desplazamiento'

# Choices para departamentos
DEPARTAMENTOS = [
    ('atlantico', 'Atlantico'),
    ('magdalena', 'Magdalena'),
    ('la_guajira', 'La Guajira'),
]

# Constantes para la app Proyectos
INGRESO = [
    ('Viabilidad', 'Viabilidad'),
    ('Desmonte', 'Desmonte'),
    ('Legalizacion', 'Legalizacion'),
]
ESTADO = [
        ('En_proceso', 'En proceso'),
        ('cancelado', 'Cancelado'),
        ('rechazado_GD', 'Rechazado GD'),
        ('incluir_contrato', 'Incluir en Contrato'),
        ('negado', 'Negado'),
        ('aprobado', 'Aprobado'),
]
ESTADO_INICIAL = [
    ('gestionar_escritorio','Gestionar desde Escritorio'),
    ('gestionar_sitio','Gestionar in Sitio'),
]
# choices para el tipo de poste
CHOICE_TIPO_POSTE = [
    ('BT', 'BT'),
    ('MT', 'MT'),
    ('MT-BT', 'MT-BT'),
    ('Torre STR', 'Torre STR'),
    ('Sin identificar', 'Sin identificar'),
]
ELEMENTOS_EXISTENTES = [
    ('Cortacircuitos/Seccionador', 'Cortacircuitos/Seccionador'),
    ('Transformador de distribucion', 'Transformador de distribución'),
    ('Interruptor de Potencia', 'Interruptor de Potencia'),
    ('Reconectador', 'Reconectador'),
]
MATERRIAL = [
    ('Concreto', 'Concreto'),
    ('Madera', 'Madera'),
    ('Metalico', 'Metálico'),
    ('Fibra', 'Fibra'),
]
ALTURA = [
    (8, '8'),
    (9, '9'),
    (10, '10'),
    (11, '11'),
    (12, '12'),
    (14, '14'),
    (16, '16'),
    (18, '18'),
    (25, '25'),
]

# Constantes para la app Postes
MATERIALES_POSTE = [
    ('Madera', 'Madera'),
    ('Concreto', 'Concreto'),
    ('Metalico', 'Metálico'),
    ('Prefabricado', 'Prefabricado'),
    ('Fibra', 'Fibra'),
]
TIPO_POSTE = [
    ('BT', 'BT'),
    ('MT', 'MT'),
    ('MT-BT', 'MT-BT'),
    ('torre_str', 'Torre STR'),
    ('sin_identificar', 'Sin Identificar'),
]
FUENTE_USOS = [
    ('Contrato', 'Contrato'),
    ('Legalizacion', 'Legalizacion'),
    ('Viabilidad', 'Viabilidad'),
]
TIPO_COORDENADA = [
    ('Real', 'Real'),
    ('Ficticio', 'Ficticio'),
]
TIPO_ELEMENTO = [
    ('Cable', 'Cable'),
    ('Caja_empalme', 'Caja empalme'),
    ('Nap', 'NAP'),
    ('Reserva', 'Reserva'),
    ('Cruce_americano', 'Cruce americano'),
    ('Gabinete', 'Gabinete'),
    ('Fuentes', 'Fuentes'),
    ('Antena', 'Antena'),
    ('Antena_bts', 'Antena BTS'),
    ('Bajante', 'Bajante'),
    ('brazo_extensor', 'Brazo extensor'),
]

# Constantes para la app Contratos
ESTADO_CHOICES = [
    ('Pendiente', 'Pendiente'),
    ('PagadaParcial', 'Pago Parcial'),
    ('Pagada', 'Pagada'),
    ('Anulada', 'Anulada'),
    ('Acuerdo de pago', 'Acuerdo de pago'),
]

# Constantes para la app Contratos
CLASIFICACION = [
    ('tipo1' , 'tipo1'),
    ('tipo2' , 'tipo2'),
    ('tipo3' , 'tipo3'),
]
ESTADOS_CONTRATO = [
    ('Vigente' , 'Vigente'),
    ('Vencido' , 'Vencido'),
    ('Pendiente' , 'Pendiente'),
]
TIPO_FECHA_RADICACION_CONTRATO = [
    ('fija' , 'Fija'),
    ('dinamica' , 'Dinámica'),
]
GARANTIA_CHOICES = [
    ('poliza_rce', 'Póliza de RCE'),
    ('poliza_cumplimiento', 'Póliza de Cumplimiento'),
]
VIGENCIA_AMPARO_CHOICES = [
    ('Igual_a_Duracion_de_Contrato_mas_12_Meses' , 'Igual a Duración de Contrato + 12 Meses'),
    ('Igual_a_Duracion_de_Contrato_mas_6_Meses' , 'Igual a Duración de Contrato + 6 Meses'),
    ('Igual_a_Duracion_de_Contrato_mas_4_Meses' , 'Igual a Duración de Contrato + 4 Meses'),
    ('Igual_a_Duracion_de_Contrato_mas_2_Meses' , 'Igual a Duración de Contrato + 2 Meses'),
]
MONTO_ASEGURADO_POLIZA_CHOICES = [
    ('15%_valor_contrato', '15% Valor del Contrato'),
    ('20%_valor_contrato', '20% Valor del Contrato'),
    ('30%_valor_contrato', '30% Valor del Contrato'),
    ('20%_valor_base_constitucion_poliza', '20% Valor base de Constitución de Póliza'),
    ('30%_valor_base_constitucion_poliza', '30% Valor base de Constitución de Póliza'),
    ('no_inferior_100_SMLMV', 'No inferior a 100 SMLMV'),
    ('no_inferior_200_SMLMV', 'No inferior a 200 SMLMV'),
    ('no_inferior_300_SMLMV', 'No inferior a 300 SMLMV'),
]

# Constantes para la app Cableoperadores
# Estados de los Contratos
ESTADOS_CONTRATO = [
    ('Contratado' , 'Contratado'),
    ('Finalizado' , 'Finalizado'),
    ('En_Renovacion' , 'En Renovacion'),
    ('Renovacion_firma_prst' , 'En Renovacion - Firma PRST'),
    ('Renovacion_firma_air_e' , 'En Renovacion - Firma AIR-E'),
    ('nuevo_firma_prst' , 'Nuevo - Firma PRST'),
    ('nuevo_firma_air_e' , 'Nuevo - Firma AIR-E'),
    ('En_Gestion' , 'En Gestion'),
    ('Sin_usos' , 'Sin Usos'),
]
Rliquidacion = [
    ('Calendarios', 'Calendarios'),
    ('Habiles', 'Habiles'),
]
# Países
PAISES = [
    ('Colombia', 'Colombia'),
]
# Departamentos de Colombia
DEPARTAMENTOS_COLOMBIA = [
    ('Amazonas', 'Amazonas'),
    ('Antioquia', 'Antioquia'),
    ('Arauca', 'Arauca'),
    ('Atlántico', 'Atlántico'),
    ('Bogotá D.C.', 'Bogotá D.C.'),
    ('Bolívar', 'Bolívar'),
    ('Boyacá', 'Boyacá'),
    ('Caldas', 'Caldas'),
    ('Caquetá', 'Caquetá'),
    ('Casanare', 'Casanare'),
    ('Cauca', 'Cauca'),
    ('Cesar', 'Cesar'),
    ('Chocó', 'Chocó'),
    ('Córdoba', 'Córdoba'),
    ('Cundinamarca', 'Cundinamarca'),
    ('Guainía', 'Guainía'),
    ('Guaviare', 'Guaviare'),
    ('Huila', 'Huila'),
    ('La Guajira', 'La Guajira'),
    ('Magdalena', 'Magdalena'),
    ('Meta', 'Meta'),
    ('Nariño', 'Nariño'),
    ('Norte de Santander', 'Norte de Santander'),
    ('Putumayo', 'Putumayo'),
    ('Quindío', 'Quindío'),
    ('Risaralda', 'Risaralda'),
    ('San Andrés y Providencia', 'San Andrés y Providencia'),
    ('Santander', 'Santander'),
    ('Sucre', 'Sucre'),
    ('Tolima', 'Tolima'),
    ('Valle del Cauca', 'Valle del Cauca'),
    ('Vaupés', 'Vaupés'),
    ('Vichada', 'Vichada'),
]
# Municipios de Colombia por departamento (lista simplificada)
MUNICIPIOS_COLOMBIA = {
    'Amazonas': [('Leticia', 'Leticia'), ('Puerto Nariño', 'Puerto Nariño')],
    'Antioquia': [
        ('Medellín', 'Medellín'), ('Envigado', 'Envigado'), ('Itagüí', 'Itagüí'),
        ('Bello', 'Bello'), ('Sabaneta', 'Sabaneta'), ('Rionegro', 'Rionegro'),
        ('Apartadó', 'Apartadó'), ('Caucasia', 'Caucasia'), ('Turbo', 'Turbo')
    ],
    'Arauca': [('Arauca', 'Arauca'), ('Arauquita', 'Arauquita'), ('Saravena', 'Saravena'), ('Tame', 'Tame')],
    'Atlántico': [
        ('Barranquilla', 'Barranquilla'), ('Soledad', 'Soledad'), ('Malambo', 'Malambo'),
        ('Puerto Colombia', 'Puerto Colombia'), ('Sabanalarga', 'Sabanalarga'),
        ('Baranoa', 'Baranoa'), ('Santo Tomás', 'Santo Tomás'), ('Juan de Acosta', 'Juan de Acosta'),
        ('Sabanagrande', 'Sabanagrande'), ('Manatí', 'Manatí'), ('Ponedera', 'Ponedera')
    ],
    'Bolívar': [('Cartagena', 'Cartagena'), ('Magangué', 'Magangué'), ('Turbaco', 'Turbaco')],
    'Boyacá': [('Tunja', 'Tunja'), ('Duitama', 'Duitama'), ('Sogamoso', 'Sogamoso'), ('Chiquinquirá', 'Chiquinquirá')],
    'Caldas': [('Manizales', 'Manizales'), ('Villamaría', 'Villamaría'), ('La Dorada', 'La Dorada')],
    'Caquetá': [('Florencia', 'Florencia'), ('San Vicente del Caguán', 'San Vicente del Caguán')],
    'Casanare': [('Yopal', 'Yopal'), ('Aguazul', 'Aguazul'), ('Villanueva', 'Villanueva')],
    'Cauca': [('Popayán', 'Popayán'), ('Santander de Quilichao', 'Santander de Quilichao'), ('Puerto Tejada', 'Puerto Tejada')],
    'Cesar': [
        ('Valledupar', 'Valledupar'), ('Aguachica', 'Aguachica'), 
        ('Codazzi', 'Codazzi'), ('Astrea', 'Astrea'), ('El Copey', 'El Copey')
    ],
    'Chocó': [('Quibdó', 'Quibdó'), ('Istmina', 'Istmina')],
    'Córdoba': [('Montería', 'Montería'), ('Cereté', 'Cereté'), ('Sahagún', 'Sahagún'), ('Lorica', 'Lorica'), ('Montelíbano', 'Montelíbano')],
    'Cundinamarca': [
        ('Chía', 'Chía'), ('Zipaquirá', 'Zipaquirá'), ('Fusagasugá', 'Fusagasugá'),
        ('Facatativá', 'Facatativá'), ('Soacha', 'Soacha'), ('Girardot', 'Girardot'), 
        ('Mosquera', 'Mosquera'), ('Bogotá', 'Bogotá'), ('Funza', 'Funza'), ('Bojacá', 'Bojacá')
    ],
    'Guainía': [('Inírida', 'Inírida')],
    'Guaviare': [('San José del Guaviare', 'San José del Guaviare')],
    'Huila': [('Neiva', 'Neiva'), ('Pitalito', 'Pitalito'), ('Garzón', 'Garzón')],
    'La Guajira': [
        ('Riohacha', 'Riohacha'), ('Maicao', 'Maicao'), ('Uribia', 'Uribia'), 
        ('San Juan del Cesar', 'San Juan del Cesar'), ('Dibulla', 'Dibulla'), 
        ('Albania', 'Albania'), ('Fonseca', 'Fonseca'), ('Hatonuevo', 'Hatonuevo'), 
        ('Barrancas', 'Barrancas'), ('Manaure', 'Manaure')
    ],
    'Magdalena': [
        ('Santa Marta', 'Santa Marta'), ('Ciénaga', 'Ciénaga'), ('Fundación', 'Fundación'),
        ('Puebloviejo', 'Puebloviejo'), ('Zona Bananera', 'Zona Bananera'), ('Aracataca', 'Aracataca')
    ],
    'Meta': [('Villavicencio', 'Villavicencio'), ('Acacías', 'Acacías'), ('Granada', 'Granada')],
    'Nariño': [('Pasto', 'Pasto'), ('Tumaco', 'Tumaco'), ('Ipiales', 'Ipiales')],
    'Norte de Santander': [('Cúcuta', 'Cúcuta'), ('Ocaña', 'Ocaña'), ('Pamplona', 'Pamplona'), ('Villa del Rosario', 'Villa del Rosario')],
    'Putumayo': [('Mocoa', 'Mocoa'), ('Puerto Asís', 'Puerto Asís'), ('Orito', 'Orito')],
    'Quindío': [('Armenia', 'Armenia'), ('Calarcá', 'Calarcá'), ('Quimbaya', 'Quimbaya')],
    'Risaralda': [('Pereira', 'Pereira'), ('Dosquebradas', 'Dosquebradas'), ('Santa Rosa de Cabal', 'Santa Rosa de Cabal')],
    'San Andrés y Providencia': [('San Andrés', 'San Andrés'), ('Providencia', 'Providencia')],
    'Santander': [
        ('Bucaramanga', 'Bucaramanga'), ('Floridablanca', 'Floridablanca'), 
        ('Girón', 'Girón'), ('Piedecuesta', 'Piedecuesta'), ('Barrancabermeja', 'Barrancabermeja')
    ],
    'Sucre': [('Sincelejo', 'Sincelejo'), ('Corozal', 'Corozal'), ('San Marcos', 'San Marcos')],
    'Tolima': [('Ibagué', 'Ibagué'), ('Espinal', 'Espinal'), ('Melgar', 'Melgar'), ('Mariquita', 'Mariquita')],
    'Valle del Cauca': [
        ('Cali', 'Cali'), ('Palmira', 'Palmira'), ('Buenaventura', 'Buenaventura'),
        ('Tuluá', 'Tuluá'), ('Buga', 'Buga'), ('Cartago', 'Cartago'), ('Jamundí', 'Jamundí')
    ],
    'Vaupés': [('Mitú', 'Mitú')],
    'Vichada': [('Puerto Carreño', 'Puerto Carreño')],
}
# Tipo de Notificaciones
TIPO_NOTIFICACION = [
    ('cobro_multa', 'Cobro de Multa'),
    ('suspension_nuevos_accesos', 'Suspensión de Nuevos Accesos'),
    ('cobro_prejuridico', 'Cobro Prejurídico'),
    ('incumplimiento_pago_factura', 'Incumplimiento de Pago de Factura'),
]