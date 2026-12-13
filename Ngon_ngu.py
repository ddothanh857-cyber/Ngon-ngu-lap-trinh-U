# Ngon_ngu.py - Trinh bien dich Ngon ngu U - Cua Dat
# Cach chay: python3 Ngon_ngu.py Hello.u
# Neu khong dua file: chay code mau Hello World

import sys
import re
import time

def lay_noi_dung(trong):
    # Lay noi dung trong << ... >>
    m = re.search(r'<<([\s\S]*?)>>', trong)
    if m:
        return m.group(1).strip()
    return trong.strip()

def chay_u(code):
    # Tach code thanh cac khoi: gop cac dong lai de hieu kieu xuong dong
    # Chuyen code thanh 1 chuoi, xu ly theo khoi { ... }
    bien = {}
    ket_qua = []

    # Loai bo dong trong
    lines = code.splitlines()
    # Gop lai de xu ly khoi
    i = 0
    # Chuyen toan bo code thanh danh sach lenh da gop
    # Don gian: noi cac dong lai, roi tach theo dong nhung giu khoi
    text = code

    # Ham lay gia tri bien / bieu thuc
    def tinh_gia_tri(expr):
        expr = expr.strip()
        # Neu la <<...>>
        if '<<' in expr:
            return lay_noi_dung(expr)
        # Neu la ten bien
        if expr in bien:
            return bien[expr]
        # Neu la so
        try:
            if '.' in expr:
                return float(expr)
            return int(expr)
        except:
            pass
        # Neu la bieu thuc a + b, a - b, a * b, a / b
        for op in ['+', '-', '*', '/']:
            if op in expr:
                parts = expr.split(op)
                if len(parts) == 2:
                    a = tinh_gia_tri(parts[0])
                    b = tinh_gia_tri(parts[1])
                    try:
                        a = float(a) if isinstance(a, str) and '.' in str(a) else int(a) if str(a).lstrip('-').isdigit() else a
                        b = float(b) if isinstance(b, str) and '.' in str(b) else int(b) if str(b).lstrip('-').isdigit() else b
                        if op == '+': return a + b
                        if op == '-': return a - b
                        if op == '*': return a * b
                        if op == '/': return a / b
                    except:
                        return expr
        return expr

    # Xu ly theo regex cho cac khoi: ten { ... } hoac lenh { ... }
    # Tim tat ca khoi dang: tu_khoa { noi_dung }
    # Dung vong lap quet text
    pos = 0
    # Tach text thanh token theo khoi
    # Tim cac lenh don khong co { } nhu Start, end, make_me_a_sandwich, clear, Pause
    # Cach don gian: dung re.finditer cho pattern khoi va lenh don

    # Tao danh sach lenh theo thu tu xuat hien
    pattern = re.compile(r'(\w+)\s*\{([\s\S]*?)\}|\b(Start|end|make_me_a_sandwich|clear)\b|sudo\s+make_me_a_sandwich|Pause\s+\d+|#.*', re.IGNORECASE)
    # Quet thu cong de giu thu tu
    # Thay vi dung regex phuc tap, xu ly theo dong + gop khoi
    dong = lines
    idx = 0
    while idx < len(dong):
        line = dong[idx].strip()
        if not line or line.lower() in ('start', 'end'):
            idx += 1
            continue
        if line.startswith('#'):
            idx += 1
            continue
        if line.lower().startswith('pause'):
            try:
                ms = int(re.search(r'\d+', line).group())
                time.sleep(ms/1000)
            except:
                pass
            idx += 1
            continue
        if line.lower() == 'clear':
            ket_qua.clear()
            idx += 1
            continue
        if 'make_me_a_sandwich' in line.lower():
            if 'sudo' in line.lower():
                ket_qua.append('OK! Co sudo la lam ngay!')
                ket_qua.append('🥪🥪🥪 Day! 3 cai banh mi!')
            else:
                ket_qua.append('🥪 Day! Banh mi cua may ne!')
            idx += 1
            continue
        if 'make_me_a_pizza' in line.lower():
            ket_qua.append('🍕 Day! Pizza ne!')
            idx += 1
            continue
        if 'make_me_a_coca' in line.lower():
            ket_qua.append('🥤 Day! Coca ne!')
            idx += 1
            continue
        # Khoi: ten { ... } hoac lenh { ... } co the tren 1 dong hoac nhieu dong
        m_khoi = re.match(r'([\w\-]+)\s*\{\s*(.*)', line)
        if m_khoi:
            ten_lenh = m_khoi.group(1)
            phan_con_lai = m_khoi.group(2).strip()
            # Dem ngoac de hieu khoi long nhau (character)
            # Bat dau da co 1 ngoac {
            dem = 1
            # Tru ngoac dong trong phan con lai
            dem += phan_con_lai.count('{') - phan_con_lai.count('}')
            parts = []
            if dem == 0:
                # Dong don: a { 10 } - lay truoc }
                noi_dung_khoi = phan_con_lai.split('}', 1)[0]
                idx += 1
            else:
                if phan_con_lai:
                    parts.append(phan_con_lai)
                idx += 1
                while idx < len(dong) and dem > 0:
                    dl = dong[idx]
                    dem += dl.count('{') - dl.count('}')
                    if dem == 0:
                        # Lay truoc } cuoi
                        parts.append(dl.split('}', 1)[0])
                    else:
                        parts.append(dl)
                    idx += 1
                noi_dung_khoi = '\n'.join(parts).strip()
                # Neu noi dung ket thuc bang } thua cua khoi con, bo di? Khong can, regex con xu ly duoc
            ten_thap = ten_lenh.lower()
            if ten_thap == 'print':
                # print { <<...>> } hoac print { bien } hoac print { <<(bien)>> }
                if '<<' in noi_dung_khoi:
                    nd = lay_noi_dung(noi_dung_khoi)
                    # Thay (bien) bang gia tri
                    def thay_bien(m):
                        ten_b = m.group(1)
                        return str(bien.get(ten_b, m.group(0)))
                    nd = re.sub(r'\((\w+)\)', thay_bien, nd)
                    ket_qua.append(nd)
                else:
                    # print { c } -> in bien c
                    ten_b = noi_dung_khoi.strip().split()[0] if noi_dung_khoi.strip() else ''
                    if ten_b in bien:
                        ket_qua.append(str(bien[ten_b]))
                    elif noi_dung_khoi.strip():
                        ket_qua.append(noi_dung_khoi.strip())
                    else:
                        pass
            elif ten_thap == 'image':
                nd = lay_noi_dung(noi_dung_khoi) if '<<' in noi_dung_khoi else noi_dung_khoi.strip()
                ket_qua.append(f'[ANH] {nd}')
            elif ten_thap == 'image_base64':
                ket_qua.append('[ANH base64] Da nhan anh base64!')
            elif ten_thap == 'animation':
                nd = lay_noi_dung(noi_dung_khoi) if '<<' in noi_dung_khoi else noi_dung_khoi.strip()
                ket_qua.append(f'[ANIMATION] {nd}')
            elif ten_thap == 'background-color':
                nd = lay_noi_dung(noi_dung_khoi) if '<<' in noi_dung_khoi else noi_dung_khoi.strip()
                ket_qua.append(f'[MAU NEN] {nd}')
            elif ten_thap == 'text-color':
                nd = lay_noi_dung(noi_dung_khoi) if '<<' in noi_dung_khoi else noi_dung_khoi.strip()
                ket_qua.append(f'[MAU CHU] {nd}')
            elif ten_thap == 'text-size':
                ket_qua.append(f'[CO CHU] {noi_dung_khoi.strip()}')
            elif ten_thap == 'font':
                nd = lay_noi_dung(noi_dung_khoi) if '<<' in noi_dung_khoi else noi_dung_khoi.strip()
                ket_qua.append(f'[FONT] {nd}')
            elif ten_thap == 'character':
                # character co the la <<Ten>> hoac khoi con ten/image/mau
                if '<<' in noi_dung_khoi and 'ten' not in noi_dung_khoi.lower():
                    ten_nv = lay_noi_dung(noi_dung_khoi)
                    ket_qua.append(f'[NHAN VAT] {ten_nv} - Xin chao, minh la {ten_nv}!')
                else:
                    # Tim ten, image, mau trong noi dung
                    ten_nv = ''
                    anh = ''
                    mau = ''
                    m_ten = re.search(r'ten\s*\{([\s\S]*?)\}', noi_dung_khoi)
                    if m_ten:
                        ten_nv = lay_noi_dung(m_ten.group(1)) if '<<' in m_ten.group(1) else m_ten.group(1).strip()
                    m_anh = re.search(r'image\s*\{([\s\S]*?)\}', noi_dung_khoi)
                    if m_anh:
                        anh = lay_noi_dung(m_anh.group(1)) if '<<' in m_anh.group(1) else m_anh.group(1).strip()
                    m_mau = re.search(r'mau\s*\{([\s\S]*?)\}', noi_dung_khoi)
                    if m_mau:
                        mau = lay_noi_dung(m_mau.group(1)) if '<<' in m_mau.group(1) else m_mau.group(1).strip()
                    ket_qua.append(f'[NHAN VAT] {ten_nv} | Anh: {anh} | Mau: {mau} | Xin chao, minh la {ten_nv}!')
            elif ten_thap in ('logo', 'sound', 'video', 'button', 'web', 'lay_web'):
                nd = noi_dung_khoi.strip()
                if nd:
                    nd2 = lay_noi_dung(nd) if '<<' in nd else nd
                    ket_qua.append(f'[{ten_thap.upper()}] {nd2}')
                else:
                    ket_qua.append(f'[{ten_thap.upper()}]')
            else:
                # Bien: ten { <<...>> } hoac a { 10 } hoac c { a + b }
                if '<<' in noi_dung_khoi:
                    bien[ten_lenh] = lay_noi_dung(noi_dung_khoi)
                else:
                    bien[ten_lenh] = tinh_gia_tri(noi_dung_khoi)
            continue
        # Lenh don khac
        idx += 1

    return ket_qua

def main():
    if len(sys.argv) > 1:
        ten_file = sys.argv[1]
        try:
            with open(ten_file, 'r', encoding='utf-8') as f:
                code = f.read()
        except:
            print(f'Khong mo duoc file {ten_file}')
            return
    else:
        # Code mau mac dinh kieu xuong dong
        code = """Start
print {
<<Hello World!>>
}
end
"""
    ket_qua = chay_u(code)
    for dong in ket_qua:
        print(dong)

if __name__ == '__main__':
    main()
