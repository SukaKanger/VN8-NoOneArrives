# ============================================================================
#  VN8 动态 CG 注册（2026-12-02）· 独立文件，不改既有静态登记表
#  动态: images/cg_motion/cgNN.webm（VP9/WebM 入包；mp4 原档留工程不入包）
#  运行时认 VP9/WebM；loop=True 循环；mp4 原档保留不动。
# ============================================================================

init offset = 12

init -1 python:

    def _fv_mot_resolve(cid):
        # 优先 webm，mp4 兜底；init 期 loader 未就绪时回落硬编码 webm 路径。
        for ext in ("webm", "mp4"):
            p = "images/cg_motion/%s.%s" % (cid, ext)
            try:
                if renpy.loadable(p):
                    return p
            except Exception:
                pass
        return "images/cg_motion/%s.webm" % cid

    def _fv_mot_static(cid):
        for ext in ("webp", "png"):
            p = "images/cg/%s.%s" % (cid, ext)
            try:
                if renpy.loadable(p):
                    return p
            except Exception:
                pass
        return "images/cg/%s.webp" % cid

image cg01_motion = Movie(play=_fv_mot_resolve("cg01"), image=_fv_mot_static("cg01"), start_image=_fv_mot_static("cg01"), loop=True)
image cg02_motion = Movie(play=_fv_mot_resolve("cg02"), image=_fv_mot_static("cg02"), start_image=_fv_mot_static("cg02"), loop=True)
image cg03_motion = Movie(play=_fv_mot_resolve("cg03"), image=_fv_mot_static("cg03"), start_image=_fv_mot_static("cg03"), loop=True)
image cg04_motion = Movie(play=_fv_mot_resolve("cg04"), image=_fv_mot_static("cg04"), start_image=_fv_mot_static("cg04"), loop=True)
image cg05_motion = Movie(play=_fv_mot_resolve("cg05"), image=_fv_mot_static("cg05"), start_image=_fv_mot_static("cg05"), loop=True)
image cg06_motion = Movie(play=_fv_mot_resolve("cg06"), image=_fv_mot_static("cg06"), start_image=_fv_mot_static("cg06"), loop=True)
image cg07_motion = Movie(play=_fv_mot_resolve("cg07"), image=_fv_mot_static("cg07"), start_image=_fv_mot_static("cg07"), loop=True)
image cg08_motion = Movie(play=_fv_mot_resolve("cg08"), image=_fv_mot_static("cg08"), start_image=_fv_mot_static("cg08"), loop=True)
image cg09_motion = Movie(play=_fv_mot_resolve("cg09"), image=_fv_mot_static("cg09"), start_image=_fv_mot_static("cg09"), loop=True)
image cg10_motion = Movie(play=_fv_mot_resolve("cg10"), image=_fv_mot_static("cg10"), start_image=_fv_mot_static("cg10"), loop=True)
image cg11_motion = Movie(play=_fv_mot_resolve("cg11"), image=_fv_mot_static("cg11"), start_image=_fv_mot_static("cg11"), loop=True)
image cg12_motion = Movie(play=_fv_mot_resolve("cg12"), image=_fv_mot_static("cg12"), start_image=_fv_mot_static("cg12"), loop=True)
image cg13_motion = Movie(play=_fv_mot_resolve("cg13"), image=_fv_mot_static("cg13"), start_image=_fv_mot_static("cg13"), loop=True)
image cg14_motion = Movie(play=_fv_mot_resolve("cg14"), image=_fv_mot_static("cg14"), start_image=_fv_mot_static("cg14"), loop=True)
image cg15_motion = Movie(play=_fv_mot_resolve("cg15"), image=_fv_mot_static("cg15"), start_image=_fv_mot_static("cg15"), loop=True)
image cg16_motion = Movie(play=_fv_mot_resolve("cg16"), image=_fv_mot_static("cg16"), start_image=_fv_mot_static("cg16"), loop=True)
image cg17_motion = Movie(play=_fv_mot_resolve("cg17"), image=_fv_mot_static("cg17"), start_image=_fv_mot_static("cg17"), loop=True)
image cg18_motion = Movie(play=_fv_mot_resolve("cg18"), image=_fv_mot_static("cg18"), start_image=_fv_mot_static("cg18"), loop=True)
image cg19_motion = Movie(play=_fv_mot_resolve("cg19"), image=_fv_mot_static("cg19"), start_image=_fv_mot_static("cg19"), loop=True)
image cg20_motion = Movie(play=_fv_mot_resolve("cg20"), image=_fv_mot_static("cg20"), start_image=_fv_mot_static("cg20"), loop=True)
image cg21_motion = Movie(play=_fv_mot_resolve("cg21"), image=_fv_mot_static("cg21"), start_image=_fv_mot_static("cg21"), loop=True)
image cg22_motion = Movie(play=_fv_mot_resolve("cg22"), image=_fv_mot_static("cg22"), start_image=_fv_mot_static("cg22"), loop=True)
image cg23_motion = Movie(play=_fv_mot_resolve("cg23"), image=_fv_mot_static("cg23"), start_image=_fv_mot_static("cg23"), loop=True)
image cg24_motion = Movie(play=_fv_mot_resolve("cg24"), image=_fv_mot_static("cg24"), start_image=_fv_mot_static("cg24"), loop=True)
image cg25_motion = Movie(play=_fv_mot_resolve("cg25"), image=_fv_mot_static("cg25"), start_image=_fv_mot_static("cg25"), loop=True)
image cg26_motion = Movie(play=_fv_mot_resolve("cg26"), image=_fv_mot_static("cg26"), start_image=_fv_mot_static("cg26"), loop=True)
image cg27_motion = Movie(play=_fv_mot_resolve("cg27"), image=_fv_mot_static("cg27"), start_image=_fv_mot_static("cg27"), loop=True)
image cg28_motion = Movie(play=_fv_mot_resolve("cg28"), image=_fv_mot_static("cg28"), start_image=_fv_mot_static("cg28"), loop=True)

# ---------- D 集（2026-12-07）新增结局槽位 · 动态登记 ----------
image cg29_motion = Movie(play=_fv_mot_resolve("cg29"), image=_fv_mot_static("cg29"), start_image=_fv_mot_static("cg29"), loop=True)
image cg30_motion = Movie(play=_fv_mot_resolve("cg30"), image=_fv_mot_static("cg30"), start_image=_fv_mot_static("cg30"), loop=True)
image cg31_motion = Movie(play=_fv_mot_resolve("cg31"), image=_fv_mot_static("cg31"), start_image=_fv_mot_static("cg31"), loop=True)
image cg32_motion = Movie(play=_fv_mot_resolve("cg32"), image=_fv_mot_static("cg32"), start_image=_fv_mot_static("cg32"), loop=True)
image cg33_motion = Movie(play=_fv_mot_resolve("cg33"), image=_fv_mot_static("cg33"), start_image=_fv_mot_static("cg33"), loop=True)
