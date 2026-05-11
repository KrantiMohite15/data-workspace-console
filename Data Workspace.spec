# -*- mode: python ; coding: utf-8 -*-

import os
from PyInstaller.utils.hooks import collect_data_files, collect_dynamic_libs, copy_metadata
from PyInstaller.building.build_main import Analysis, PYZ, EXE, COLLECT

# vl-convert-python
vl_convert_data = collect_data_files("vl_convert")
vl_convert_bins = collect_dynamic_libs("vl_convert")
vl_convert_meta = copy_metadata("vl-convert-python")


# --- Directories ---
BASE_DIR = os.path.abspath(".")
DIST_DIR = os.path.join(BASE_DIR, "dist")
BUILD_DIR = os.path.join(BASE_DIR, "build")



# --- Absolute paths to resources ---
ICON_FILE = os.path.join(BASE_DIR, "icon.ico")
CSS_DIR = os.path.join(BASE_DIR, "css")

# --- Collect additional data files ---
torch_data = collect_data_files("torch")
transformers_data = collect_data_files("transformers", include_py_files=True)
st_data = collect_data_files("sentence_transformers", include_py_files=True)
llama_cpp_data = collect_data_files("llama_cpp", include_py_files=True)  # new




# --- Datas: copy icon.svg and css folder to root of dist ---
datas = [
    (ICON_FILE, "."),
    (CSS_DIR, "css"),
] + torch_data + transformers_data + st_data + llama_cpp_data + vl_convert_data + vl_convert_meta

# --- Hidden imports ---
hiddenimports = [
    "PySide6.QtCore",
    "PySide6.QtGui",
    "PySide6.QtWidgets",
    "anthropic",
    "openai",
    "altair",
    "sqlalchemy.dialects.sqlite",
    "sqlalchemy.dialects.mysql",
    "sqlalchemy.dialects.postgresql",
    "sqlalchemy.dialects.mssql",
    "sqlalchemy.dialects.oracle",
    "pymysql",
    "psycopg2",
    "pyodbc",
    "cx_Oracle",
    "oracledb",
    "sentence_transformers.SentenceTransformer",
    "transformers.models.auto.modeling_auto",
    "vl_convert",
    "llama_cpp",  # new
    "vl_convert.vl_convert",
]

# --- Excludes ---
excludes = [
    "tensorflow",
    "keras",
    "tensorboard",
    "tkinter",
]

# --- Analysis ---
a = Analysis(
    ["main.py"],
    pathex=[BASE_DIR],
    binaries=vl_convert_bins, 
    datas=datas,
    hiddenimports=hiddenimports,
    excludes=excludes,
    noarchive=False,
)

# --- PYZ ---
pyz = PYZ(a.pure, a.zipped_data)

# --- EXE ---
exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="QueryBench",
    console=True,
	icon="icon.ico",
)

# --- COLLECT ---
coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    name="QueryBench",
    distpath=DIST_DIR,
)