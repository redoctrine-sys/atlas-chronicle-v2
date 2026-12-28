import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","..","creator","scripts"))
from PIL import Image
from warp_cakupan import warp_panel,coverage_dari_panel,blend_langkah,blend_langkah_terukur,cek_coverage_luar_nol,cek_tepi_panel,qc_tepi_panel
# panel merah diskala 0,5 di tengah kanvas 200x100
panel=Image.new("RGB",(200,100),(200,30,30))
b=warp_panel(panel,(100,50),0.5,(100,50),(200,100))
cov=coverage_dari_panel(b)
assert cov[0,0]==0 and cov[-1,-1]==0 and cov[50,100]==1.0, cov[0,0]
assert cek_coverage_luar_nol(b,(50,25,150,75))==[]
# negatif: kanvas pucat lama (coverage luar ~0,93) harus FAIL
lama=Image.new("RGBA",(200,100),(238,226,198,238))
assert cek_coverage_luar_nol(lama,(50,25,150,75))
# blend: luar panel piksel a utuh, dalam panel berubah
a=Image.new("RGB",(200,100),(10,20,30))
out=blend_langkah(a,b,1.0)
assert out.getpixel((0,0))==(10,20,30) and out.getpixel((100,50))==(200,30,30)
# Cacat Skipper 2026-12-28 frame 4s: coverage keras rect
# panel (gradien 1,0) wajib FAIL QC tepi panel.
keras=qc_tepi_panel(cov)
assert keras["maks_gradien_coverage"]==1.0 and keras["status"]=="FAIL",keras
assert cek_tepi_panel(cov)
assert cek_tepi_panel(b)  # panel RGBA mentah juga FAIL
# Blend feathered (default) di frame 960x540: tepi lolos
# QC, tengah panel berubah, jauh di luar a utuh, dan tepat
# di luar rect tidak ada halo hitam (warna tepi panel
# diperpanjang, bukan hitam transparan).
besar=warp_panel(Image.new("RGB",(960,540),(30,180,30)),(480,270),0.5,(480,270),(960,540))
a2=Image.new("RGB",(960,540),(200,30,30))
out2,tepi=blend_langkah_terukur(a2,besar,0.5)
assert tepi["status"]=="PASS" and 0<tepi["maks_gradien_coverage"]<=tepi["ambang_gradien_coverage"],tepi
assert cek_tepi_panel(__import__("numpy").zeros((4,4)))==[]
assert out2.getpixel((480,270))==(115,105,30),out2.getpixel((480,270))
assert out2.getpixel((10,10))==(200,30,30)
luar=out2.getpixel((235,270))  # rect x240..720, tepat di luar tepi
assert min(luar)>=25 and luar[0]>100,luar  # campuran a/b, bukan halo gelap
print("tepi feathered gradien",tepi["maks_gradien_coverage"],"PASS; keras 1.0 FAIL")
print("test_warp_cakupan PASS")
