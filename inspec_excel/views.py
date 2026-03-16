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


# ── Helpers ───────────────────────────────────────────────────────────────────

def _val(ws, coordinate):
    return ws[coordinate].value

def _set(ws, coordinate, value):
    ws[coordinate] = value

def cm_to_px(cm):
    return int(cm * 96 / 2.54)

# Imagen → (celda, ancho_cm, alto_cm)
IMAGE_POSITIONS = [
    ("AJ4",  7.3,  7.55),
    ("AO4",  7.3,  7.55),
    ("AU4",  22.0, 13.55),
    ("AJ19", 7.16, 6.7),
    ("AO19", 7.16, 6.7),
]

def _read_source_info(ws_src):
    return {
        "nombre_proyecto": _val(ws_src, "G8"),
        "operador":        str(_val(ws_src, "T8") or "").strip(),
        "fecha_levant":    _val(ws_src, "G9"),
        "tipo_cable":      str(_val(ws_src, "T9") or "").strip(),
        "ciudad":          str(_val(ws_src, "G10") or "").strip(),
        "total_postes":    _val(ws_src, "T10"),
        "barrio":          str(_val(ws_src, "G11") or "").strip(),
        "hilos":           _val(ws_src, "W11"),
    }

def _read_pole_rows(ws_src):
    SOURCE_COLS = [
        "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
        "N", "O", "P", "Q",
        "R", "S", "T", "U", "V", "W", "X",
        "Y", "Z", "AA", "AB",
        "AC", "AD", "AE", "AF", "AG", "AH", "AI",
        "AJ", "AK", "AL",
        "AM", "AN", "AO", "AP",
        "AQ", "AR",
    ]
    rows = []
    for row_idx in range(18, ws_src.max_row + 1):
        item_val = ws_src.cell(row=row_idx, column=4).value
        if item_val is None:
            break
        poste = ws_src.cell(row=row_idx, column=5).value
        direccion = ws_src.cell(row=row_idx, column=6).value
        if poste is None and direccion is None:
            break
        row_data = {}
        for col_letter in SOURCE_COLS:
            col_idx = openpyxl.utils.column_index_from_string(col_letter)
            row_data[col_letter] = ws_src.cell(row=row_idx, column=col_idx).value
        rows.append(row_data)
    return rows

SRC_TO_DST = {
    "D": "C", "E": "D",
    "F": "F", "G": "G", "H": "H", "I": "I", "J": "J",
    "K": "K", "L": "L", "M": "M", "N": "N", "O": "O",
    "P": "P", "Q": "Q",
    "R": "R", "S": "S", "T": "T", "U": "U", "V": "V",
    "W": "W", "X": "X", "Y": "Y", "Z": "Z",
    "AA": "AA", "AB": "AB", "AC": "AC", "AD": "AD",
    "AE": "AE", "AF": "AF", "AG": "AG", "AH": "AH",
    "AI": "AI", "AJ": "AJ", "AK": "AK", "AL": "AL",
    "AM": "AM", "AN": "AN", "AO": "AO", "AP": "AP",
    "AQ": "AQ",
}


# ── Main transformation ───────────────────────────────────────────────────────

def transform_excel(source_file_obj, template_path, image_files):
    """
    source_file_obj : archivo xlsm subido
    template_path   : ruta al template en el servidor
    image_files     : lista de hasta 5 objetos InMemoryUploadedFile (pueden ser None)
    """
    wb_src = openpyxl.load_workbook(source_file_obj, keep_vba=False, data_only=True)
    ws_src = wb_src["Caracterización"]
    wb_dst = openpyxl.load_workbook(template_path)

    info  = _read_source_info(ws_src)
    poles = _read_pole_rows(ws_src)

    # ── CARACTERIZACIÓN ───────────────────────────────────────────────────────
    ws_car = wb_dst["CARACTERIZACIÓN"]
    _set(ws_car, "G7",  info["nombre_proyecto"])
    _set(ws_car, "T7",  info["operador"])
    _set(ws_car, "G8",  info["fecha_levant"])
    _set(ws_car, "T8",  info["tipo_cable"])
    _set(ws_car, "G9",  info["ciudad"])
    _set(ws_car, "T9",  info["total_postes"])
    _set(ws_car, "G10", info["barrio"])
    _set(ws_car, "T10", info["hilos"])

    for r in range(18, 118):
        for col_letter in SRC_TO_DST.values():
            ws_car.cell(row=r, column=openpyxl.utils.column_index_from_string(col_letter)).value = None

    for i, row_data in enumerate(poles):
        dst_row = 18 + i
        for src_col, dst_col in SRC_TO_DST.items():
            val = row_data.get(src_col)
            ws_car.cell(row=dst_row, column=openpyxl.utils.column_index_from_string(dst_col)).value = val

    # ── VIABILIDAD ────────────────────────────────────────────────────────────
    ws_via = wb_dst["VIABILIDAD"]
    _set(ws_via, "B2", info["operador"])
    _set(ws_via, "C2", info["nombre_proyecto"])
    _set(ws_via, "D2", info["ciudad"])
    _set(ws_via, "I3", datetime.today())

    # ── IMÁGENES ──────────────────────────────────────────────────────────────
    for idx, img_file in enumerate(image_files):
        if img_file is None:
            continue
        celda, ancho_cm, alto_cm = IMAGE_POSITIONS[idx]
        img_bytes = io.BytesIO(img_file.read())
        xl_img = XLImage(img_bytes)
        xl_img.width  = cm_to_px(ancho_cm)
        xl_img.height = cm_to_px(alto_cm)
        ws_via.add_image(xl_img, celda)

    # ── Guardar ───────────────────────────────────────────────────────────────
    output = io.BytesIO()
    wb_dst.save(output)
    output.seek(0)
    return output, info["nombre_proyecto"]


# ── Django view ───────────────────────────────────────────────────────────────

@api_view(["POST"])
@parser_classes([MultiPartParser])
@permission_classes([IsAuthenticated])
def transformar_excel(request):
    """
    POST /api/inspec-excel/transformar/
    Campos multipart:
      - archivo        : .xlsm de Caracterización  (obligatorio)
      - imagen_1 … imagen_5 : imágenes del mapa     (obligatorio x5)
    """
    archivo = request.FILES.get("archivo")
    if not archivo:
        return Response({"error": "Debes enviar el campo 'archivo'."}, status=400)

    allowed_ext = (".xlsm", ".xlsx", ".xls")
    if not archivo.name.lower().endswith(allowed_ext):
        return Response({"error": "Solo se aceptan archivos Excel (.xlsm, .xlsx, .xls)."}, status=400)

    # Recoger las 5 imágenes (None si no viene alguna)
    image_files = [request.FILES.get(f"imagen_{i}") for i in range(1, 6)]

    missing = [i + 1 for i, f in enumerate(image_files) if f is None]
    if missing:
        return Response(
            {"error": f"Faltan las imágenes: {', '.join(f'imagen_{n}' for n in missing)}"},
            status=400,
        )

    template_path = os.path.join(settings.BASE_DIR, "templates_excel", "Inf_Viabilidad_ESC.xlsx")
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