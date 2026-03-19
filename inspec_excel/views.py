import io
import os
from datetime import datetime

import openpyxl
from openpyxl.drawing.image import Image as XLImage
from django.conf import settings
from django.http import HttpResponse
from rest_framework.decorators import api_view, parser_classes, permission_classes
from rest_framework.parsers import MultiPartParser
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response


# ── Constantes ────────────────────────────────────────────────────────────────

IMAGE_POSITIONS = [
    ("AJ4",  7.3,  7.55),
    ("AO4",  7.3,  7.55),
    ("AU4",  22.0, 13.55),
    ("AJ19", 7.16, 6.7),
    ("AO19", 7.16, 6.7),
]

POLE_COLUMNS = [
    "D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X",
    "Y","Z","AA","AB","AC","AD","AE","AF","AG","AH","AI","AJ","AK","AL","AM","AN","AO","AP","AQ","AR",
]

PRST_DICT = {
    "AIRE": "AIR-E S.A.S E.S.P",
    "AIRTEK CARRIER SERVICES": "AIRTEK CARRIER SERVICES S.A.S.",
    "MUNICIPAL DE MAICAO": "ALCALDÍA MUNICIPAL DE MAICAO",
    "TOTAL CONEXION": "ALIADOS EN COMUNICACION NET",
    "APC LINK": "APC LINK S.A.S.",
    "AUDICOL": "AULAS DIGITALES DE COLOMBIA S.A.S.",
    "AWATA WIRELESS": "AWATA WIRELESS S.A.S.",
    "AZTECA": "AZTECA COMUNICACIONES COLOMBIA S.A.S",
    "AZTECA TELECOMUNICACIONES": "AZTECA COMUNICACIONES COLOMBIA S.A.S",
    "MEGATEL": "BITEL DE COLOMBIA SAS",
    "CABLE EXPRESS": "CABLE EXPRESS DE COLOMBIA LTDA",
    "CABLE GUAJIRA LTDA": "CABLE GUAJIRA LTDA",
    "CABLE HOGAR.NET": "CABLE HOGAR.NET S.A.S.",
    "CAFETEL COMMUNICATIONS GROUP": "CAFETEL COMMUNICATIONS GROUP SAS",
    "CARIBE INTERCOMUNICACIONES": "CARIBE INTERCOMUNICACIONES S.A.S.",
    "CARIBETECH": "CARIBETECH S.A.S",
    "CIRION TECHNOLOGIES COLOMBIA": "CIRION TECHNOLOGIES COLOMBIA S.A.S",
    "MOVISTAR": "COLOMBIA TELECOMUNICACIONES S.A E.S.P",
    "COMUNET TELECOMUNICACIONES": "COMUNET TELECOMUNICACIONES S.A.S.",
    "CLARO": "COMUNICACIÓN CELULAR COMCEL S.A",
    "COMUNICACIONES TERRESTRES DE COLOMBIA": "COMUNICACIONES TERRESTRES DE COLOMBIA S.A.S.",
    "CONETTA": "CONETTA S.A.S",
    "CGVE": "CONSTRUCCIÓN, GESTIÓN, VELOCIDAD Y ESTRATEGIAS DE TELECOMUNICACIONES SAS",
    "MEDIACOMMERCE": "MEDIA COMMERCE PARTNERS S.A.S.",
    "UFINET": "UFINET COLOMBIA S.A.S.",
    "TIGO": "UNE EPM TELECOMUNICACIONES S.A.",
    "ETB": "EMPRESA DE TELECOMUNICACIONES DE BOGOTÁ S.A. ESP",
    "LIBERTY": "LIBERTY NETWORKS DE COLOMBIA S.A.S.",
    "C&W NETWORK": "LIBERTY NETWORKS DE COLOMBIA S.A.S.",
}

CIUDAD_DEPTO = {
    "barranquilla": "Atlántico", "baranoa": "Atlántico", "campo de la cruz": "Atlántico",
    "candelaria": "Atlántico", "galapa": "Atlántico", "juan de acosta": "Atlántico",
    "luruaco": "Atlántico", "malambo": "Atlántico", "manati": "Atlántico",
    "palmar de varela": "Atlántico", "piojó": "Atlántico", "polonuevo": "Atlántico",
    "ponedera": "Atlántico", "puerto colombia": "Atlántico", "repelon": "Atlántico",
    "sabanagrande": "Atlántico", "sabanalarga": "Atlántico", "santa lucia": "Atlántico",
    "santo tomás": "Atlántico", "soledad": "Atlántico", "suan": "Atlántico",
    "tubara": "Atlántico", "tubará": "Atlántico",
    "riohacha": "La Guajira", "albania": "La Guajira", "barrancas": "La Guajira",
    "dibulla": "La Guajira", "distraccion": "La Guajira", "el molino": "La Guajira",
    "fonseca": "La Guajira", "hatonuevo": "La Guajira", "la jagua del pilar": "La Guajira",
    "maicao": "La Guajira", "manaure": "La Guajira", "san juan del cesar": "La Guajira",
    "uribia": "La Guajira", "urumita": "La Guajira", "villanueva": "La Guajira",
    "santa marta": "Magdalena", "aracataca": "Magdalena", "cerro de san antonio": "Magdalena",
    "chivolo": "Magdalena", "cienaga": "Magdalena", "ciénaga": "Magdalena",
    "concordia": "Magdalena", "el piñon": "Magdalena", "el reten": "Magdalena",
    "fundacion": "Magdalena", "fundación": "Magdalena", "pedraza": "Magdalena",
    "pivijay": "Magdalena", "plato": "Magdalena", "puebloviejo": "Magdalena",
    "remolino": "Magdalena", "salamina": "Magdalena", "sitionuevo": "Magdalena",
    "tenerife": "Magdalena", "zapayan": "Magdalena", "zona bananera": "Magdalena",
}

# Columnas VLOOKUP en ANALISIS DE ESC → letra columna en CARACTERIZACIÓN
# Patrón: dest_col_letter: car_col_letter
ESC_VLOOKUP_COLS = {
    'D': 'N',  'E': 'R',  'F': 'S',  'G': 'T',  'H': 'U',  'I': 'V',
    'J': 'W',  'K': 'X',  'L': 'Y',  'M': 'Z',  'N': 'AA', 'O': 'AB',
    'Q': 'AC', 'R': 'AD', 'S': 'AF', 'T': 'AH', 'U': 'AJ', 'V': 'AK',
    'W': 'AL', 'X': 'AM', 'Y': 'AN', 'Z': 'AO', 'AA': 'AP',
}

# Columnas IF en ANALISIS DE ESC → letra columna en CARACTERIZACIÓN
ESC_IF_COLS = {
    'AF': 'K', 'AG': 'N', 'AH': 'R', 'AI': 'S', 'AJ': 'T',
    'AK': 'U', 'AL': 'V', 'AM': 'W', 'AN': 'X',
}

# Fórmulas VIABILIDAD para filas extra (>100 postes)
# (col_letter, formula_template) — usar {r} para row, {e} para la celda E{r}
VIA_EXTRA_COLS = [
    # E: N°Poste desde CARACTERIZACIÓN
    ('E',  "=IF(CARACTERIZACIÓN!D{car_row}=\"\",\"\",CARACTERIZACIÓN!D{car_row})"),
    # F-M: datos de ANALISIS DE ESC usando offset de columna
    ('F',  "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,2,0))"),
    ('G',  "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,15,0))"),
    ('H',  "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,16,0))"),
    ('I',  "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,17,0))"),
    ('J',  "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,18,0))"),
    ('K',  "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,19,0))"),
    ('L',  "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,20,0))"),
    ('M',  "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,21,0))"),
    # O: N°Poste (misma que E)
    ('O',  "=$E{r}"),
    # P-V: datos inspección
    ('P',  "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,31,0))"),
    ('Q',  "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,32,0))"),
    ('R',  "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,33,0))"),
    ('S',  "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,34,0))"),
    ('T',  "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,35,0))"),
    ('U',  "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,36,0))"),
    ('V',  "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,37,0))"),
    # X: N°Poste
    ('X',  "=$E{r}"),
    # Y: Altura inspección
    ('Y',  "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,31,0))"),
    # Z-AF: proyectados
    ('Z',  "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,15,0))"),
    ('AA', "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,16,0))"),
    ('AB', "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,17,0))"),
    ('AC', "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,18,0))"),
    ('AD', "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,19,0))"),
    ('AE', "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,20,0))"),
    ('AF', "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AP,21,0))"),
    # AH: validación
    ('AH', "=IF($E{r}=\"\",\"\",VLOOKUP($E{r},'ANALISIS DE ESC'!$C:$AR,42,0))"),
]


# ── Helpers ───────────────────────────────────────────────────────────────────

def cm_to_px(cm):
    return int(cm * 96 / 2.54)


def _clean(val):
    return str(val or "").strip().rstrip("/").strip()


def _read_source_info(ws_src):
    celdas_posibles = ["T10", "U10", "V10", "W10", "X10", "Y10", "Z10"]
    valor_hilos = ""

    for celda in celdas_posibles:
        valor = _clean(ws_src[celda].value)
        if valor != "": 
            valor_hilos = valor
            break
    return {
        "nombre_proyecto": _clean(ws_src["G8"].value),
        "operador_corto":  _clean(ws_src["T8"].value),
        "fecha_levant":    ws_src["G9"].value,
        "tipo_cable":      _clean(ws_src["T9"].value),
        "ciudad":          _clean(ws_src["G10"].value),
        "total_postes":    ws_src["T10"].value,
        "barrio":          _clean(ws_src["G11"].value),
        "hilos":           valor_hilos
    }


def _lookup_prst_largo(operador_corto):
    key = operador_corto.strip().upper()
    for corto, largo in PRST_DICT.items():
        if corto.upper() == key:
            return largo
    return operador_corto


def _lookup_departamento(ciudad):
    return CIUDAD_DEPTO.get(ciudad.strip().lower(), "")


def _read_pole_rows(ws_src):
    rows = []
    for row_idx in range(18, ws_src.max_row + 1):
        item = ws_src.cell(row=row_idx, column=4).value   # D = ÍTEM
        if item is None:
            break
        # Verificar que la fila tiene datos reales (no solo el número secuencial)
        # Usamos DIRECCIÓN (col F) o COORDENADAS (col G) como indicador
        direccion   = ws_src.cell(row=row_idx, column=6).value   # F = DIRECCIÓN
        coordenadas = ws_src.cell(row=row_idx, column=7).value   # G = COORDENADAS
        propietario = ws_src.cell(row=row_idx, column=8).value   # H = PROPIETARIO
        if not direccion and not coordenadas and not propietario:
            break  # Fila vacía — fin de postes reales
        row_data = {}
        for col_letter in POLE_COLUMNS:
            col_idx = openpyxl.utils.column_index_from_string(col_letter)
            row_data[col_letter] = ws_src.cell(row=row_idx, column=col_idx).value
        rows.append(row_data)
    return rows


def _col(letter):
    return openpyxl.utils.column_index_from_string(letter)


# ── Escritura CARACTERIZACIÓN ─────────────────────────────────────────────────
def _write_caracterizacion(ws_car, info, poles):
    n = len(poles)
    max_car_row = 17 + max(n, 1)

    ws_car["G7"]  = info["nombre_proyecto"]
    ws_car["T7"]  = info["operador_corto"]
    ws_car["G8"]  = info["fecha_levant"]
    ws_car["T8"]  = info["tipo_cable"]
    ws_car["G9"]  = info["ciudad"]
    ws_car["T9"]  = info["total_postes"]
    ws_car["G10"] = info["barrio"]
    ws_car["T10"] = info["hilos"]

    # Limpiar celdas viejas
    for r in range(18, 518):
        for col_letter in POLE_COLUMNS:
            ws_car.cell(row=r, column=_col(col_letter)).value = None

    # Escribir los datos poste por poste
    for i, row_data in enumerate(poles):
        dst_row = 18 + i
        for col_letter in POLE_COLUMNS:
            valor = row_data.get(col_letter)
            
            # ── Lógica especial para la columna H (Propietario) ──
            if col_letter == "H":
                # Convertimos el texto a minúsculas para evitar fallos si escriben "AIR-E", "air-e" o "Air-e"
                propietario_texto = str(valor or "").strip().lower()
                
                if propietario_texto == "air-e s.a.s. esp" or propietario_texto == "aire":
                    valor = "Air-e "
                else:
                    valor = "Otro "
            # ─────────────────────────────────────────────────────

            ws_car.cell(row=dst_row, column=_col(col_letter)).value = valor
            
# ── Escritura ANALISIS DE ESC ─────────────────────────────────────────────────

def _write_analisis_esc(ws_esc, poles):
    n = len(poles)
    car_range_end = 17 + n  # fila final del rango en CARACTERIZACIÓN
    
    # Fila donde empiezan los datos en ANALISIS DE ESC
    start_row = 6
    # Última fila que tendrá datos reales
    end_row = start_row + max(n - 1, 0)

    # ── 1. Limpiar B y C en todas las filas de datos originales (6-505)
    for r in range(6, 506):
        ws_esc.cell(r, 2).value = None
        ws_esc.cell(r, 3).value = None

    # ── 2. Escribir ÍTEM y N°POSTE solo para los postes reales
    for i, row_data in enumerate(poles):
        r = 6 + i
        ws_esc.cell(r, 2).value = row_data.get("D")  # ÍTEM
        ws_esc.cell(r, 3).value = row_data.get("E")  # N°POSTE

    # ── 3. Si hay más de 100 postes, actualizar rango VLOOKUP en filas existentes
    if n > 100:
        new_range = f"CARACTERIZACIÓN!$D$18:$AR${car_range_end}"
        old_range = "CARACTERIZACIÓN!$D$18:$AR$117"
        for r in range(6, 106):
            for col_letter in ESC_VLOOKUP_COLS:
                col_idx = _col(col_letter)
                v = ws_esc.cell(r, col_idx).value
                if v and old_range in str(v):
                    ws_esc.cell(r, col_idx).value = str(v).replace(old_range, new_range)

    # ── 4. Agregar filas de fórmulas para postes >100
    if n > 100:
        new_range = f"CARACTERIZACIÓN!$D$18:$AR${car_range_end}"
        for i in range(100, n):
            r = 6 + i
            car_row = 18 + i  # fila correspondiente en CARACTERIZACIÓN

            # VLOOKUP formulas
            for dest_col, car_col in ESC_VLOOKUP_COLS.items():
                ws_esc.cell(r, _col(dest_col)).value = (
                    f"=VLOOKUP($C{r}, {new_range}, "
                    f"COLUMN(CARACTERIZACIÓN!{car_col}1)"
                    f"-COLUMN(CARACTERIZACIÓN!$D$1)+1, 0)"
                )

            # IF formulas (referencias directas a CARACTERIZACIÓN)
            for dest_col, car_col in ESC_IF_COLS.items():
                ws_esc.cell(r, _col(dest_col)).value = (
                    f"=IF(CARACTERIZACIÓN!{car_col}{car_row}=\"\",\"\","
                    f"CARACTERIZACIÓN!{car_col}{car_row})"
                )

            # AR: fórmula de validación
            ws_esc.cell(r, _col('AR')).value = (
                f"=+IF(OR(AND(SUM($R{r}:$AA{r})>0,$AF{r}<>\"N/A\"),"
                f"$AE{r}=\"No Conforme\",$AO{r}=\"No\"),\"Validar\",\"Ok\")"
            )
            
    # ── 5. ELIMINAR FILAS SOBRANTES (Efecto Ctrl + -)
    # Suponiendo que la plantilla de ANALISIS DE ESC originalmente llega hasta la fila 505
    # (basado en el bucle for r in range(6, 506) de limpieza que tenías)
    template_end_row = 505 
    
    first_empty_row = end_row + 1
    rows_to_delete = template_end_row - first_empty_row + 1
    
    if rows_to_delete > 0:
        ws_esc.delete_rows(first_empty_row, rows_to_delete)


# Columnas de fórmulas a limpiar en filas de postes de VIABILIDAD
VIA_FORMULA_COLS = ['C','E','F','G','H','I','J','K','L','M','O','P','Q','R','S','T','U','V','X','Y','Z','AA','AB','AC','AD','AE','AF','AH']



# ── Escritura VIABILIDAD extra (>100 postes) ─────────────────────────────────
def _procesar_tabla_viabilidad(ws_via, poles):
    n = len(poles)
    start_row = 7
    end_row = start_row + max(n - 1, 0)
    
    # ── 1. Ajustar el tamaño de la tabla (Efecto Ctrl + -)
    if n < 100:
        first_empty = end_row + 1
        # Calculamos cuántas filas sobran exactamente hasta la 106
        rows_to_delete = 106 - first_empty + 1
        if rows_to_delete > 0:
            ws_via.delete_rows(first_empty, rows_to_delete)
        
        # Al borrar las filas vacías, la fila de Total (107) sube y queda justo aquí:
        total_row = first_empty
        
    elif n > 100:
        # Si hay más de 100, inyectamos las fórmulas para los postes extra
        for i in range(100, n):
            r = 7 + i
            car_row = 18 + i
            for col_letter, formula_tpl in VIA_EXTRA_COLS:
                ws_via.cell(r, _col(col_letter)).value = formula_tpl.format(r=r, car_row=car_row)
        total_row = end_row + 1
        
    else:
        # Si son exactamente 100 postes
        total_row = 107 

    # ── 2. REESCRIBIR LAS FÓRMULAS DE TOTALES (La magia para que no haya errores)
    # Al escribirlas de nuevo, nos aseguramos de que no haya #¡REF!
    total_sums = {
        'F': 'Total',
        'G': f"=SUM(G{start_row}:G{end_row})",
        'H': f"=SUM(H{start_row}:H{end_row})",
        'I': f"=SUM(I{start_row}:I{end_row})",
        'J': f"=SUM(J{start_row}:J{end_row})",
        'K': f"=SUM(K{start_row}:K{end_row})",
        'L': f"=SUM(L{start_row}:L{end_row})",
        'M': f"=SUM(M{start_row}:M{end_row})",
        'P': 'Total',
        'Q': f"=SUM(Q{start_row}:Q{end_row})",
        'R': f"=SUM(R{start_row}:R{end_row})",
        'S': f"=SUM(S{start_row}:S{end_row})",
        'T': f"=SUM(T{start_row}:T{end_row})",
        'U': f"=SUM(U{start_row}:U{end_row})",
        'V': f"=SUM(V{start_row}:V{end_row})",
        'Y': 'Total',
        'Z': f"=SUM(Z{start_row}:Z{end_row})",
        'AA': f"=SUM(AA{start_row}:AA{end_row})",
        'AB': f"=SUM(AB{start_row}:AB{end_row})",
        'AC': f"=SUM(AC{start_row}:AC{end_row})",
        'AD': f"=SUM(AD{start_row}:AD{end_row})",
        'AE': f"=SUM(AE{start_row}:AE{end_row})",
        'AF': f"=SUM(AF{start_row}:AF{end_row})",
    }

    # Escribimos los totales y forzamos la negrita
    for col_letter, value in total_sums.items():
        cell = ws_via.cell(total_row, _col(col_letter))
        cell.value = value
        cell.font = openpyxl.styles.Font(bold=True)
        
def transform_excel(source_file_obj, template_path, image_files):
    wb_src = openpyxl.load_workbook(source_file_obj, keep_vba=False, data_only=True)

    sheet_name = None
    for name in wb_src.sheetnames:
        if name.strip().upper() == "CARACTERIZACIÓN":
            sheet_name = name
            break
    if sheet_name is None:
        raise KeyError("'Caracterización'")
    ws_src = wb_src[sheet_name]

    wb_dst = openpyxl.load_workbook(template_path)

    info         = _read_source_info(ws_src)
    poles        = _read_pole_rows(ws_src)
    prst_largo   = _lookup_prst_largo(info["operador_corto"])
    ciudad_fmt   = info["ciudad"].title()
    departamento = _lookup_departamento(info["ciudad"])

    # ── CARACTERIZACIÓN
    _write_caracterizacion(wb_dst["CARACTERIZACIÓN"], info, poles)

    # ── ANALISIS DE ESC
    _write_analisis_esc(wb_dst["ANALISIS DE ESC"], poles)

    # ── VIABILIDAD
    ws_via = wb_dst["VIABILIDAD"]
    _procesar_tabla_viabilidad(ws_via, poles)
      # agregar filas extra (>100)
    ws_via["B2"] = prst_largo
    ws_via["C2"] = info["nombre_proyecto"]
    ws_via["D2"] = ciudad_fmt
    ws_via["E2"] = departamento
    ws_via["I3"] = datetime.today()

    # ── IMÁGENES
    for idx, img_file in enumerate(image_files):
        if img_file is None:
            continue
        celda, ancho_cm, alto_cm = IMAGE_POSITIONS[idx]
        img_bytes = io.BytesIO(img_file.read())
        xl_img = XLImage(img_bytes)
        xl_img.width  = cm_to_px(ancho_cm)
        xl_img.height = cm_to_px(alto_cm)
        ws_via.add_image(xl_img, celda)

    output = io.BytesIO()
    wb_dst.save(output)
    output.seek(0)
    return output, info["nombre_proyecto"]


# ── Django view ───────────────────────────────────────────────────────────────

@api_view(["POST"])
@parser_classes([MultiPartParser])
@permission_classes([IsAuthenticated])
def transformar_excel(request):
    archivo = request.FILES.get("archivo")
    if not archivo:
        return Response({"error": "Debes enviar el campo 'archivo'."}, status=400)

    if not archivo.name.lower().endswith((".xlsm", ".xlsx", ".xls")):
        return Response({"error": "Solo se aceptan archivos Excel (.xlsm, .xlsx, .xls)."}, status=400)

    image_files = [request.FILES.get(f"imagen_{i}") for i in range(1, 6)]
    missing = [i + 1 for i, f in enumerate(image_files) if f is None]
    if missing:
        return Response(
            {"error": f"Faltan las imágenes: {', '.join(f'imagen_{n}' for n in missing)}"},
            status=400,
        )

    template_path = os.path.join(settings.BASE_DIR, "templates_excel", "Inf_Viabilidad_ESCc.xlsx")
    if not os.path.exists(template_path):
        return Response({"error": "Template no encontrado en el servidor."}, status=500)

    try:
        output, project_name = transform_excel(archivo, template_path, image_files)
    except KeyError as e:
        return Response(
            {"error": f"El archivo no tiene la hoja esperada: {e}. "
                      "Asegúrate de subir el archivo de Caracterización correcto."},
            status=400,
        )
    except Exception as e:
        return Response({"error": f"Error procesando el archivo: {str(e)}"}, status=500)

    safe_name = str(project_name or "viabilidad").replace(" ", "_").replace("/", "-")
    filename  = f"Inf_Viabilidad_{safe_name}.xlsx"

    response = HttpResponse(
        output.read(),
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
    response["Content-Disposition"] = f'attachment; filename="{filename}"'
    return response