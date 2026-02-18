# Air-e_api

Proyecto Django REST API para gestión de datos de proyectos, contratos, facturación, inventario y geodatos.

**Tabla de contenidos**
- **Resumen**
- **Instalación**
- **Configuración y variables de entorno**
- **Autenticación (JWT)**
- **Diagrama ER (Mermaid)**
- **Apps y Endpoints**
  - authentication
  - cableoperadores
  - contratos
  - facturacion
  - proyectos
  - postes
  - inspectores
  - coordenadas
- **Ejemplos de uso (curl + JSON)**
- **Ejecución y pruebas**
- **Contribución y licencia**

---

**Resumen**

- **Proyecto**: API REST construida con Django + Django REST Framework para administrar operadores de cable, contratos, facturación, proyectos de campo (inspecciones) y geodatos.
- **Ubicación principal de configuración**: [API/settings.py](API/settings.py)
- Archivos útiles: [manage.py](manage.py), [Pipfile](Pipfile), [requirements.txt](requirements.txt), [build.sh](build.sh)

**Instalación (local)**

1. Crear entorno e instalar dependencias:

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
o
pip install pipenv
pipenv install
pipenv shell
```

2. Variables de entorno: crear un `.env` con al menos las siguientes variables (nombres tal como aparecen en `API/settings.py`):

- `SECRET_KEY`
- `DB_NAME_POSTGRES`, `DB_USER_POSTGRES`, `DB_PASSWORD_POSTGRES`, `DB_HOST_POSTGRES`, `DB_PORT_POSTGRES`
- `HOST_FRONTEND`, `HOST_FRONTEND_A`, `HOST_TUNEL`
- `RENDER_EXTERNAL_HOSTNAME` (opcional en despliegues)

3. Migraciones y superusuario:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

**Configuración y puntos clave**

- **INSTALLED_APPS**: incluye `rest_framework`, `rest_framework_simplejwt`, `django_filters`, `corsheaders` y las apps del proyecto: `cableoperadores`, `contratos`, `facturacion`, `proyectos`, `authentication`, `inspectores`, `postes`, `coordenadas`.
- **MIDDLEWARE**: `whitenoise.middleware.WhiteNoiseMiddleware` y `corsheaders.middleware.CorsMiddleware` están configurados (nota: `SecurityMiddleware` aparece duplicado en el archivo).
- **CORS / CSRF**: `CORS_ALLOWED_ORIGINS` y `CSRF_TRUSTED_ORIGINS` se leen desde `.env` (HOST_FRONTEND, HOST_FRONTEND_A, HOST_TUNEL).
- **DATABASES**: predeterminado usa PostgreSQL con `sslmode: require`. Alternativas comentadas (MySQL/SQLite) existen en el archivo.
- **CACHES**: `FileBasedCache` en `cache/` con timeout 900s.
- **REST_FRAMEWORK** (resumen):
  - Autenticación: `rest_framework_simplejwt.authentication.JWTAuthentication` y `SessionAuthentication`.
  - Renderers: JSON + Browseable + XML/CSV/YAML (se habilitan renderers adicionales).
  - Filtros: `DjangoFilterBackend`, `SearchFilter`, `OrderingFilter`.
  - Permisos por defecto: `IsAuthenticated`.
  - Throttling: `anon:100/day`, `user:2000/day`.
  - Paginación: `PageNumberPagination`, `PAGE_SIZE: 49`.
- **SIMPLE_JWT**: `ACCESS_TOKEN_LIFETIME=60 minutos`, `REFRESH_TOKEN_LIFETIME=1 día`, `AUTH_HEADER_TYPES=['Bearer']`.
- **Static files**: `whitenoise.storage.CompressedManifestStaticFilesStorage` en producción; `STATIC_ROOT=staticfiles/`.

---

**Autenticación (JWT)**

- Endpoints (registrados en [API/urls.py](API/urls.py)):
  - `POST /api/token/` → `TokenObtainPairView` (obtener access + refresh)
  - `POST /api/token/refresh/` → `TokenRefreshView`
  - `POST /api/token/verify/` → `TokenVerifyView`
  - `POST /api/auth/register/` → registro de usuario (ver `authentication/urls.py`)
  - `GET /api/auth/user/` → perfil del usuario autenticado

---

**Diagrama ER (simplificado)**

```mermaid
erDiagram
    CABLEOPERADORES ||--o{ CONTRATOS : tiene
    CABLEOPERADORES ||--o{ POSTES : tiene
    CABLEOPERADORES ||--o{ FACTURACION : tiene
    CONTRATOS ||--o{ Cable : contiene
    CONTRATOS ||--o{ Caja_empalme : contiene
    CONTRATOS ||--o{ Reserva : contiene
    PROYECTOS ||--o{ IngresoProyecto : contiene
    PROYECTOS ||--o{ InventarioGeneral : contiene
    PROYECTOS ||--o{ PrstsInspeccionados : contiene
    INSPECTORES ||--o{ KMZImport : sube
    KMZImport ||--o{ GeoFeature : contiene
    GeoFeature ||--o{ GeoPoint : contiene
    FACTURACION ||--o{ registro_pago : tiene
    FACTURACION ||--o{ Acuerdo_pago : tiene

    CABLEOPERADORES {
      int id
      string nombre
      string NIT
      string direccion
    }
    CONTRATOS {
      int id
      int cableoperador_id
      string estado_contrato
      date inicio_vigencia
      date fin_vigencia
      decimal valor_contrato
    }
    POSTES {
      int id
      string numero_poste
      int cableoperador_id
      string tipo_poste
    }
    FACTURACION {
      int id
      int cableoperador_id
      date Fecha_facturacion
      decimal Valor_facturado_iva
      date Fecha_vencimiento
      string estado
    }
    PROYECTOS {
      string OT_AIRE
      int datos_ingreso_id
      string estado_actual
    }
    KMZImport {
      int id
      string filename
      datetime uploaded_at
    }
```

---

**Apps y Endpoints (resumen por app)**

- **authentication**
  - Propósito: registro y perfil de usuarios.
  - Serializers: `RegisterSerializer` (campos: username, password, password2, email, first_name, last_name), `UserSerializer` (id, username, email, first_name, last_name, is_inspector, is_staff).
  - Vistas/URLs: `POST /api/auth/register/` → `RegisterView`; `GET /api/auth/user/` → `UserProfileView`.

- **cableoperadores**
  - Propósito: administración de PRST y notificaciones.
  - Modelos principales: `Cableoperadores` (nombre [unique], nombre_largo, NIT, RegistroTic, CodigoInterno, pais, departamento, ciudad, direccion, Representante, telefono, correo, ejecutiva (FK User), observaciones, estado, vencimiento_factura, preliquidacion_num, preliquidacion_letra, respuesta_preliquidacion), `Notificacion` (FK cableoperador, tipo_notificacion, fecha).
  - Serializers: `CableoperadoresSerializer` (nested `ejecutiva`), `CableoperadoresSimpleSerializer`, `NotificacionSerializer`.
  - Vistas/URLs:
    - `GET|POST /api/cableoperadores/list/` → `CableoperadoresList`
    - `GET|PUT|PATCH|DELETE /api/cableoperadores/detail/<pk>/` → `CableoperadoresDetail`
    - `GET|POST /api/cableoperadores/<cableoperador_pk>/notificaciones/` → `NotificacionListByCableoperador`

- **contratos**
  - Propósito: gestión de contratos y sus detalles (Cable, Caja_empalme, Reserva, Nap).
  - Modelos: `Contratos` (cableoperador FK, estado_contrato, duracion_anos, inicio_vigencia, fin_vigencia, valor_contrato, validaciones para evitar múltiples 'Vigente' por operador), `Cable`, `Caja_empalme`, `Reserva`, `Nap` (OneToOne con Contratos para detalles de conteos).
  - Serializers: `ContratoSerializer` (anida `nap`, `cable`, `caja_empalme`, `reserva`, lógica personalizada en create/update), `CableoperadorSerializer` (incluye `get_contrato_vigente`).
  - Vistas/URLs:
    - `GET|POST /api/contratos/list/` → `ContratoViewSet` (filtros, búsqueda)
    - `GET|PUT|PATCH|DELETE /api/contratos/list/<pk>/` → `ContratoDetailViewSet`

- **facturacion**
  - Propósito: facturas, registros de pago y acuerdos de pago.
  - Modelos: `Facturacion` (cableoperador FK, Mes_uso, Fecha_facturacion, Num_factura, Valor_facturado_iva, Fecha_vencimiento, estado, esta_vencida calculado), `registro_pago` (factura FK, fecha_pago, periodo_pago, monto_pagado, fecha_confirmacion), `Acuerdo_pago`.
  - Serializers: `FacturaSerializer` (campos computados: monto_pagado, monto_pendiente, estado, esta_vencida), `RegistroPagoSerializer`, `AcuerdoPagoSerializers`.
  - Vistas/URLs:
    - `GET|POST /api/facturas/` → `FacturaListCreateView`
    - `GET|PUT|PATCH|DELETE /api/facturas/<pk>/` → `FacturaDetailView`
    - `GET|POST /api/facturas/pagos/` → `RegistroPagoListCreateView`
    - `GET|PUT|DELETE /api/facturas/pagos/<pk>/` → `RegistroPagoDetailView`
    - `GET|POST /api/facturas/acuerdos/` → `AcuerdoPagoListCreateView`

- **proyectos**
  - Propósito: gestión de ingresos de proyectos, inspecciones y inventario de campo.
  - Modelos destacados: `IngresoProyecto` (OT_AIRE primary key, OT_PRST, nombre, ubicacion, fechas), `Proyectos` (relaciona `IngresoProyecto`), `ProyectosInspeccion`, `InventarioGeneral`, `PrstsInspeccionados`.
  - Serializers: `IngresoProyectoSerializer` (genera `OT_AIRE` en create), `ProyectosSerializer` (gestiona nested OneToOne), `InventarioGeneralSerializer`, `PrstsInspeccionadosSerializers`.
  - Vistas/URLs (ejemplos):
    - `GET|POST /api/proyectos/ingreso/` → `IngresoProyectoView`
    - `GET|PUT|DELETE /api/proyectos/ingreso/<pk>/` → `SingleIngresoProyectoView`
    - `GET|POST /api/proyectos/list/` → `ProyectosView`
    - `GET|POST /api/proyectos/inventario/` → `InventarioGeneralView`

- **postes**
  - Propósito: inventario de postes y sus atributos.
  - Modelo: `Postes` (object_id, numero_poste, elementos_existentes, codigo_poste, material_poste, tipo_poste, altura_poste, departamento, municipio, cantidad_prst, cableoperador FK, coordenada_x/coordenada_y, etc.).
  - Serializers: `PostesSerializer` (incluye campo calculado `total_elementos` = `cantidad_elemento * factor_multiplicador`).
  - Vistas/URLs:
    - `GET|POST /api/postes/` → `PostesListCreateView`
    - `GET|PUT|DELETE /api/postes/<pk>/` → `PostesDetailView`
    - `GET /api/postes/cableoperador/<cableoperador_id>/` → `PostesByCableoperadorView`

- **inspectores**
  - Propósito: perfiles de inspectores y carga de ficheros KMZ con features y puntos.
  - Modelos: `Inspectores` (OneToOne con User, especialidad), `KMZImport` (filename, uploaded_at, features_count), `GeoFeature`, `GeoPoint`.
  - Serializers: `KMZImportSerializer` (filtra features en to_representation), `GeoFeatureSerializer`, `GeoPointSerializer`.
  - Vistas/URLs:
    - `GET|POST /api/inspectores/` → `InspectoresView`
    - `GET|POST /api/inspectores/kmz-imports/` → `KMZImportListCreateView`
    - `GET /api/inspectores/kmz-imports-novinculados/` → `KMZImportNOVinculados`

- **coordenadas**
  - Propósito: exportaciones y utilidades para datos geoespaciales.
  - Vistas/URLs:
    - `GET /api/coordenadas/exportar-gps/<pk>/` → exporta features de KMZImport a Excel
    - `GET /api/coordenadas/exportar-inventario/<pk>/` → exporta inventario de un proyecto
    - `GET /api/coordenadas/exportar-inventario-hoy/` → exporta inventarios del día

> Nota: para detalles completos de campos revisa los archivos de modelos y serializers referenciados (ej. [cableoperadores/models.py](cableoperadores/models.py)).

---

**Ejemplos de uso**

- Obtener token (ejemplo `curl`):

```bash
curl -X POST http://127.0.0.1:8000/api/token/ -H "Content-Type: application/json" -d '{"username":"admin","password":"mi_pass"}'
```

Respuesta (ejemplo):

```json
{
  "refresh": "<refresh_token>",
  "access": "<access_token>"
}
```

- Llamada a endpoint protegido (ejemplo `curl`):

```bash
curl -H "Authorization: Bearer <access_token>" http://127.0.0.1:8000/api/cableoperadores/list/
```

- Crear un `Cableoperadores` (ejemplo JSON):

POST `/api/cableoperadores/list/` con header Authorization

```json
{
  "nombre": "Operador X",
  "nombre_largo": "Operador X S.A.",
  "NIT": "80000000-0",
  "direccion": "Calle Falsa 123",
  "ejecutiva_id": 1
}
```

---

**Ejecución y pruebas**

- Ejecutar tests:

```bash
python manage.py test
```

- Comprobaciones rápidas:
  - `python manage.py migrate`
  - `python manage.py createsuperuser`
  - `python manage.py runserver`

---

**Contribución**

- Abrir issues o pull requests hacia este repositorio.
- Antes de enviar PR: asegurarse que las migraciones necesarias están incluidas, que `python manage.py test` pasa localmente y que se documentan cambios en el README.

**Licencia**

- Añade un archivo `LICENSE` si deseas publicar el proyecto con una licencia explícita. Por defecto, incluiré una nota para elegir licencia en PR.

---

Si quieres, genero además diagramas ER más detallados (uno por app) y los incluyo como archivos Mermaid/PNG. ¿Deseas que añada también imágenes exportadas (PNG/SVG) del diagrama ER en una carpeta `docs/`?
