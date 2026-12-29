import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","..","creator","scripts"))
from model_30s import (cek_deklarasi_model_30s,WAJIB,
    cek_model_30s_beat,cek_kartu_subtitle,merah_rgb,
    persen_environment_overlay,cek_banner_dua_layer,
    cek_lima_vonis,FPS_KANONIK)
baik=dict(WAJIB,jalan_tampil=True,base_sumber="dem",jumlah_label=23,hold_nonwash_sebelum_reveal_detik=0.445,hold_wash_sesudah_reveal_detik=0.5,plakat_subtitle="satu-baris-30s")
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
assert cek_deklarasi_model_30s(dict(baik,kamera_ease="linear"),2000)
assert cek_deklarasi_model_30s(dict(baik,skala_zoom="linear"),2000)
assert cek_deklarasi_model_30s(dict(baik,match_zoom_durasi_detik=1.0),2000)
assert cek_deklarasi_model_30s(dict(baik,wash_reveal_durasi_detik=0.2),2000)
assert cek_deklarasi_model_30s(dict(baik,chip_merah_pop_detik=2.0),2000)
assert cek_deklarasi_model_30s(dict(baik,still_kenburns_persen=12),2000)
assert cek_deklarasi_model_30s(dict(baik,sfx_offset_event_detik=0.5),2000)
assert cek_deklarasi_model_30s({k:v for k,v in baik.items() if k!="hold_nonwash_sebelum_reveal_detik"},2000)
assert cek_deklarasi_model_30s(dict(baik,hold_wash_sesudah_reveal_detik=3.0),2000)
assert cek_deklarasi_model_30s(dict(baik,plakat_subtitle="terkunci-dua-baris"),2000)==[]
assert cek_deklarasi_model_30s(dict(baik,plakat_subtitle="bebas"),2000)
assert cek_deklarasi_model_30s(dict(baik,warp_panel_dem="tanpa-warp-render-per-frame"),2000)
assert cek_deklarasi_model_30s(dict(baik,kompas="code-drawn"),2000)
assert cek_deklarasi_model_30s(dict(baik,graticule="tidak-ada"),2000)
assert cek_deklarasi_model_30s(dict(baik,grain_kertas="tidak-ada"),2000)
assert cek_deklarasi_model_30s(dict(baik,vignette="tidak-ada"),2000)
assert cek_deklarasi_model_30s(dict(baik,marker_kota="titik-code"),2000)
assert cek_deklarasi_model_30s(dict(baik,marker_titik_code=True),2000)
assert cek_deklarasi_model_30s(dict(baik,audio_satu_pass="produksi"),2000)
assert cek_deklarasi_model_30s(dict(baik,base_zoom_leg="ne-sr-flash"),2000)
assert cek_deklarasi_model_30s(dict(baik,mask_coverage_luar_panel=0.89),2000)
assert cek_deklarasi_model_30s(dict(baik,bingkai_pucat=True),2000)
assert cek_deklarasi_model_30s({k:v for k,v in baik.items() if k!="mask_coverage_luar_panel"},2000)
assert cek_deklarasi_model_30s(dict(baik,warp_kanvas="parchment-238-226-198"),2000)
assert cek_deklarasi_model_30s(dict(baik,chip_tahun_model="c3c-ribbon"),2000)
assert cek_deklarasi_model_30s(dict(baik,chip_c3c=True),2000)
assert cek_deklarasi_model_30s({k:v for k,v in baik.items() if k!="chip_tahun_model"},2000)
assert cek_deklarasi_model_30s(dict(baik,chip_tahun_warna_blip="parchment"),2000)
# P0-5: gate model 30s hanya zoom kontinu. War/micro tanpa
# deklarasi LOLOS; kontinu tanpa deklarasi lengkap GAGAL.
assert cek_model_30s_beat("war",None,None,350)==[]
assert cek_model_30s_beat("micro",None,None,20)==[]
assert cek_model_30s_beat("kontinu",None,None,2000)
assert cek_model_30s_beat("kontinu","prolog-30s-manual",None,2000)
assert cek_model_30s_beat("kontinu",None,baik,2000)
assert cek_model_30s_beat("kontinu","prolog-30s-manual",
    {k:v for k,v in baik.items() if k!="jumlah_label"},2000)
assert cek_model_30s_beat("kontinu","prolog-30s-manual",baik,2000)==[]
assert cek_model_30s_beat("world","prolog-30s-manual",
    dict(baik,jumlah_label=None,jalan_tampil=False),12000)==[]
assert cek_model_30s_beat("world",None,None,12000)
assert cek_model_30s_beat("region","prolog-30s-manual",baik,2000)
# frame_km salah tipe tidak meledak (gate frame_km yang FAIL)
assert cek_model_30s_beat("kontinu","prolog-30s-manual",baik,"800km")==[]
# P0-7 subtitle satu pada satu waktu: kartu detik tetap
# berganti boleh, tumpang tindih / daftar string dobel gagal.
assert cek_kartu_subtitle([{"teks":"a","mulai_detik":0,"selesai_detik":2},
    {"teks":"b","mulai_detik":2,"selesai_detik":4}])==[]
assert cek_kartu_subtitle([{"teks":"a","mulai_detik":0,"selesai_detik":3},
    {"teks":"b","mulai_detik":2,"selesai_detik":4}])
assert cek_kartu_subtitle(["a","b"])
assert cek_kartu_subtitle(["a"])==[]
assert cek_kartu_subtitle([{"teks":"a","mulai_detik":2,"selesai_detik":2}])
# P2 ambang merah satu konstanta bersama GA/SC.
assert merah_rgb([179,38,30]) and merah_rgb([154,44,36])
assert not merah_rgb([248,235,203]) and not merah_rgb([74,58,40])
assert merah_rgb([170,120,120])  # selisih tepat 50: merah
assert not merah_rgb([169,120,120])
# Skema kanonik environment_overlay dihitung satu definisi.
_p,_e=persen_environment_overlay({"frame_px":[1000,1000],
    "bbox_terburuk":[{"jenis":"kompas","bbox_px":[0,0,100,100]}]})
assert _e==[] and abs(_p-1.0)<1e-9
_p,_e=persen_environment_overlay({"frame_px":[1000,1000],"bbox_terburuk":[]})
assert _e==[] and _p==0.0
assert persen_environment_overlay(None)[0] is None
assert persen_environment_overlay({"frame_px":[1000,1000],
    "bbox_terburuk":[{"jenis":"subtitle","bbox_px":[0,0,10,10]}]})[1]
# Skema kanonik banner pasukan[].banner.layer*_ref; alias
# deprecated banner[].layer1/layer2 masih diterima.
assert cek_banner_dua_layer(
    pasukan=[{"pihak":"mongol","wujud":"banner","banner":{
        "layer1_ref":"l1.png","layer2_ref":"l2.png",
        "coa_centered":True,"margin_px":29}}],
    banner_tampil=True)==[]
assert cek_banner_dua_layer(
    pasukan=[{"pihak":"mongol","wujud":"banner","banner":{
        "layer1_ref":"l1.png"}}],banner_tampil=True)
assert cek_banner_dua_layer(banner_lama=[{"layer1":"l1.png",
    "layer2":"l2.png","coa_centered":True,"margin_px":8}],
    banner_tampil=True)==[]
assert cek_banner_dua_layer(banner_tampil=True)
assert cek_banner_dua_layer(
    pasukan=[{"pihak":"mongol","wujud":"blok"}])==[]
# Lima vonis terkunci 2026-12-28 07:03: cek bersama gate 04+08.
assert FPS_KANONIK==24
_vonis=dict(fps=24,jalur_renderer="render_frame_peta.py",
    subtitle_dibakar_di="07-assembly",subtitle_terbakar=False,
    wash=[{"negara":"abbasid","penuh_detik":5.545,
           "hilang_mulai_detik":8.545}],
    mask={"status_kunci":"TEST"},banner={"status_kunci":"UJI"})
assert cek_lima_vonis(_vonis,mask_tampil=True,banner_tampil=True)==[]
assert cek_lima_vonis(dict(_vonis,fps=30))
assert cek_lima_vonis(dict(_vonis,fps=None))
assert cek_lima_vonis(dict(_vonis,jalur_renderer="block_engine.py"))
assert cek_lima_vonis(dict(_vonis,subtitle_dibakar_di="05-video-creator"))
assert cek_lima_vonis(dict(_vonis,subtitle_terbakar=True))
assert cek_lima_vonis(dict(_vonis,subtitle_terbakar=True,
    mode_uji=True))==[]
assert cek_lima_vonis(dict(_vonis,wash=[{"negara":"x",
    "penuh_detik":5.5,"hilang_mulai_detik":7.4}]))
assert cek_lima_vonis(dict(_vonis,wash=[{"negara":"x",
    "penuh_detik":5.5,"hilang_mulai_detik":7.5}]))==[]
assert cek_lima_vonis(dict(_vonis,wash=[{"negara":"x"}]))
assert cek_lima_vonis(dict(_vonis,mask={"status_kunci":"terkunci"}))
assert cek_lima_vonis(dict(_vonis,banner={"status_kunci":"terkunci"}))
assert cek_lima_vonis({k:v for k,v in _vonis.items()
    if k!="mask"},mask_tampil=True)
# ep1/riwayat bebas fps+jalur, status tetap dinilai.
assert cek_lima_vonis(dict(_vonis,fps=30,
    jalur_renderer="block_engine.py"),episode=1)==[]
assert cek_lima_vonis(dict(_vonis,
    mask={"status_kunci":"terkunci"}),episode=1)
# Sonnet 1-9 negatif: kasus lama wajib FAIL.
from model_30s import cek_sonnet_1_9 as _sonnet
_lab=[{"kelas":"kota-cerita","teks":"Karbala","lonlat":[44,32],
       "gelombang":"regional","sisi_label":"kiri"}]
_pin=[{"teks":"","lonlat":[44,32],"kelas":"kota-cerita",
       "gelombang":"regional","aset_ref":"pin-sedang.png","tinggi":40}]
_g=_sonnet(labels=_lab,pins=_pin,panel=[{}],
    data_blok={"subjek_kota":"Baghdad","kota_regional":[],
      "kota_lokal":["Karbala"],"label_wilayah_wajib":["Syria"],
      "sungai_wajib":["Tigris"],"chip_tanggal":"10 Feb 1258"},
    wash=[{"negara":"abbasid","tint":0.5,"penuh_detik":5,
           "hilang_mulai_detik":15}],
    subtitle_kartu=[{"teks":"Zoom toward Baghdad,"}],chip=[],
    world_furniture={},artefak=[],wajib_tanggal=True)
assert len(_g)>=9, _g
# Wilayah tanpa data jalan (R-34, Skipper 2026-12-29 10:51 WIB).
from model_30s import _aset_jalan, cek_data_wilayah as _dw
assert _aset_jalan("baghdad") and not _aset_jalan("dali")
_kota="kota-koordinat-zoom-kontinu-umum.csv"
_ok={"wilayah":"dali","sumber_daftar_kota":_kota,
     "jalan_tidak_ada":"belum ada data jalan Dali di repo"}
assert _dw(_ok)==[], _dw(_ok)
for _rusak in ({"jalan_tidak_ada":True},{"jalan_tidak_ada":""},
               {"jalan_tidak_ada":None},{"wilayah":"baghdad"},
               {"sumber_jalan":"baghdad-road.png"}):
    assert _dw(dict(_ok,**_rusak)), _rusak
# Pihak baru lewat registri + alias (R-31): kata VO persis.
import tier_render as _tr
assert _tr.check_mask_gate(["Venetian"],["venice"])==[]
assert _tr.check_mask_gate(["Genoese","Mongol"],["genoa"])==[]
assert _tr.check_mask_gate(["Mongol"],["venice"])==["venice"]
print("test_model_30s PASS")
