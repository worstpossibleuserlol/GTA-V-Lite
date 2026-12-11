#!/usr/bin/env python3
"""Collect a privacy-conscious, read-only Android device profile through ADB."""
from __future__ import annotations
import argparse, json, shutil, subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Sequence

PROPERTIES = {
    "manufacturer":"ro.product.manufacturer","model":"ro.product.model","device":"ro.product.device",
    "android_release":"ro.build.version.release","android_sdk":"ro.build.version.sdk","build_id":"ro.build.id",
    "hardware":"ro.hardware","soc_model":"ro.soc.model","primary_abi":"ro.product.cpu.abi",
    "abi_list":"ro.product.cpu.abilist","opengl_es_version":"ro.opengles.version"
}
def run_adb(adb:str, serial:str|None, args:Sequence[str], timeout:int=15)->str:
    cmd=[adb]+(["-s",serial] if serial else [])+list(args)
    r=subprocess.run(cmd,capture_output=True,text=True,timeout=timeout,check=False)
    if r.returncode: raise RuntimeError(r.stderr.strip() or f"ADB exit {r.returncode}")
    return r.stdout.strip()
def collect_report(adb:str="adb",serial:str|None=None)->dict:
    if shutil.which(adb) is None and not Path(adb).is_file(): raise FileNotFoundError(adb)
    lines=run_adb(adb,None,["devices"]).splitlines()[1:]
    online=[p[0] for line in lines if len(p:=line.split())>=2 and p[1]=="device"]
    if serial is None:
        if len(online)!=1: raise RuntimeError(f"Expected one online device; found {len(online)}. Supply --serial.")
        serial=online[0]
    if serial not in online: raise RuntimeError("Selected device is not online.")
    props={name:run_adb(adb,serial,["shell","getprop",key]) for name,key in PROPERTIES.items()}
    abi=[x for x in props["abi_list"].split(",") if x]; props["abi_list"]=abi
    sdk=props["android_sdk"]
    report={"schema_version":1,"captured_at":datetime.now(timezone.utc).isoformat(),
      "method":"read-only ADB getprop","device":props,
      "arm64_v8a_available":"arm64-v8a" in abi or props["primary_abi"]=="arm64-v8a",
      "vulkan":{"status":"not_queried"},"runtime":{"status":"not_tested"},
      "privacy":{"serial_saved":False,"android_id_queried":False,"imei_queried":False,"build_fingerprint_queried":False}}
    if sdk.isdigit(): report["device"]["android_sdk"]=int(sdk)
    return report
def main()->int:
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--adb",default="adb");p.add_argument("--serial");p.add_argument("--output",default="device-report.json");a=p.parse_args()
    try: Path(a.output).write_text(json.dumps(collect_report(a.adb,a.serial),indent=2)+"\n",encoding="utf-8")
    except (OSError,subprocess.TimeoutExpired,RuntimeError) as e: p.exit(2,f"error: {e}\n")
    print(f"Saved {a.output}; Vulkan and runtime remain untested.");return 0
if __name__=="__main__": raise SystemExit(main())
