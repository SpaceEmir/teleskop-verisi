import lightkurve as lk
import matplotlib.pyplot as plt

results = lk.search_lightcurve(
    "TIC 86396382",  # WASP-12 yıldızı
    mission="TESS",
    sector=20,
    author="SPOC",
    exptime=120,  # saniye
)

print(results)
if len(results) == 0:
    raise SystemExit("WASP-12 için gözlem bulunamadı.")

curve = results[0].download()
if curve is None:
    raise SystemExit("Gözlem indirilemedi.")

ax = curve.remove_nans().normalize().plot()
ax.set_title("WASP-12 | TESS Sector 20")
plt.show()