import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","..","creator","scripts"))
from model_30s import cek_deklarasi_model_30s,WAJIB
baik=dict(WAJIB,jalan_tampil=True,base_sumber="dem",jumlah_label=23)
assert cek_deklarasi_model_30s(baik,2000)==[]
assert cek_deklarasi_model_30s(None,2000)
assert cek_deklarasi_model_30s(dict(baik,warp=True),2000)
assert cek_deklarasi_model_30s(dict(baik,jalan_tampil=False),2000)
assert cek_deklarasi_model_30s(dict(baik,pin_aset="titik-code"),2000)
assert cek_deklarasi_model_30s(dict(baik,encode_preset="veryfast"),2000)
assert cek_deklarasi_model_30s(dict(baik,blend_awal_zoom_frame=0),2000)
assert cek_deklarasi_model_30s(dict(baik,blend_akhir_zoom_frame=0),2000)
assert cek_deklarasi_model_30s({k:v for k,v in baik.items() if k!="blend_awal_zoom_frame"},2000)
assert cek_deklarasi_model_30s(dict(baik,base_sumber="ne-sr-grade-v4-uji"),2000)
assert cek_deklarasi_model_30s(dict(baik,base_sumber=None),2000)
assert cek_deklarasi_model_30s(dict(baik,subtitle_timing="bobot-panjang-teks"),2000)
assert cek_deklarasi_model_30s({k:v for k,v in baik.items() if k!="subtitle_timing"},2000)
assert cek_deklarasi_model_30s(dict(baik,label_transisi="pop"),2000)
assert cek_deklarasi_model_30s(dict(baik,label_transisi="fade-waktu-tetap"),2000)
assert cek_deklarasi_model_30s({k:v for k,v in baik.items() if k!="label_region_ramp_deg"},2000)
assert cek_deklarasi_model_30s(dict(baik,label_alpha_min=0),2000)
assert cek_deklarasi_model_30s(dict(baik,jumlah_label=24),2000)==[]
assert cek_deklarasi_model_30s(dict(baik,jumlah_label=7),2000)
assert cek_deklarasi_model_30s(dict(baik,jumlah_label=25),2000)
assert cek_deklarasi_model_30s({k:v for k,v in baik.items() if k!="jumlah_label"},2000)
assert cek_deklarasi_model_30s(dict(baik,kepadatan_label="renggang"),2000)
assert cek_deklarasi_model_30s(dict(baik,jumlah_label=None,jalan_tampil=False),12000)==[]
print("test_model_30s PASS")
