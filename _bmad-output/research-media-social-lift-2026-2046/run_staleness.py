import json, subprocess
from pathlib import Path
root=Path(r"C:\Users\USER\Documents\DEV\BMAD-MNNZ")
skill=Path(r"C:\Users\USER\.agents\skills\bmad-deep-recon")
ws=root/"_bmad-output"/"research-media-social-lift-2026-2046"
windows={"demography":36,"social-connection":24,"public-health-guidance":24,"media-behavior":24,"creator-trust":24,"digital-market":12,"platform-reach":6,"regulatory":1,"intervention-evidence":36,"philanthropy":36,"legal":1,"trust-transfer":12,"csr-trust":60,"intergenerational-evidence":60,"social-prescribing":12,"local-partners":12,"animal-welfare":36,"animal-business":36,"animal-fraud":12,"tax":24,"affordability":24}
cmd=[r"C:\Python315\python.exe",str(skill/"scripts"/"recon_kit.py"),"staleness",str(ws/"claims.json"),"--windows",json.dumps(windows),"--today","2026-12-14"]
subprocess.run(cmd,check=False)
