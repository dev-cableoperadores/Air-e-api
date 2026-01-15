# diccionario de pais, departamento y municipio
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