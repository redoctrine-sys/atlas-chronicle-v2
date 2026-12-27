import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","..","creator","scripts"))
from PIL import Image
from warp_cakupan import warp_panel,coverage_dari_panel,blend_langkah,cek_coverage_luar_nol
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
print("test_warp_cakupan PASS")
