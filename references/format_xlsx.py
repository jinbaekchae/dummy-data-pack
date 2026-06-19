# -*- coding: utf-8 -*-
"""xlsx 더미 표준 서식 (dummy-data-pack 4-0).
   헤더 색·볼드·테두리 + 칸너비 자동(한글 2폭) + 틀고정 + 필터.
   사용: format_xlsx_dir("<폴더>")  또는  format_one("<file.xlsx>")
"""
import glob, os
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.utils import get_column_letter

HEADER_FILL = PatternFill("solid", fgColor="4472C4")   # 표준 블루 (브랜드색으로 교체 가능)
HEADER_FONT = Font(bold=True, color="FFFFFF", size=11)
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
CENTER = Alignment(horizontal="center", vertical="center")
LEFT = Alignment(horizontal="left", vertical="center")


def _w(v):
    """표시폭: CJK(한글·한자·가나)는 약 2폭으로 환산."""
    s = "" if v is None else str(v)
    return sum(2 if ord(c) > 0x2E80 else 1 for c in s)


def format_one(path):
    wb = load_workbook(path)
    ws = wb.active
    maxr, maxc = ws.max_row, ws.max_column
    for c in range(1, maxc + 1):                 # 헤더(1행)
        cell = ws.cell(1, c)
        cell.fill = HEADER_FILL; cell.font = HEADER_FONT
        cell.alignment = CENTER; cell.border = BORDER
    for c in range(1, maxc + 1):                 # 데이터 테두리 + 칸너비
        mw = _w(ws.cell(1, c).value)
        for r in range(2, maxr + 1):
            cell = ws.cell(r, c)
            cell.border = BORDER; cell.alignment = LEFT
            mw = max(mw, _w(cell.value))
        ws.column_dimensions[get_column_letter(c)].width = min(mw + 3, 60)
    ws.row_dimensions[1].height = 22
    ws.freeze_panes = "A2"                        # 1행 틀 고정
    ws.auto_filter.ref = f"A1:{get_column_letter(maxc)}{maxr}"   # 자동 필터
    wb.save(path)


def format_xlsx_dir(base):
    for p in sorted(glob.glob(os.path.join(base, "**", "*.xlsx"), recursive=True)):
        if os.path.basename(p).startswith("~$"):   # 엑셀 임시 잠금파일 제외
            continue
        format_one(p)
        print(f"  {p}: 서식 적용")
