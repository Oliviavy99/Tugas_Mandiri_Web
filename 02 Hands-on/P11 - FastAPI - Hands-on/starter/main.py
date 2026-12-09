
from fastapi import FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="API KRS")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA: list[dict] = [
    {"kode": "IF25-22014", "nama": "Pengembangan Aplikasi Web", "sks": 3},
    {"kode": "IF25-22017", "nama": "Pengembangan Aplikasi Mobile", "sks": 3},
    {"kode": "IF25-21012", "nama": "Basis Data", "sks": 3},
    {"kode": "IF25-21099", "nama": "Kerja Praktik", "sks": 2},
]


@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}


# Bagian 2 Nomor 1: GET /matkul
@app.get("/matkul")
def daftar(sks: int | None = None, batas: int = 9):
    hasil = [m for m in DATA if sks is None or m["sks"] == sks]
    return hasil[:batas]


@app.get("/matkul/{kode}")
def detail(kode: str):
    for m in DATA:
        if m["kode"] == kode:
            return m

    raise HTTPException(
        status_code=404,
        detail="Mata kuliah tidak ditemukan"
    )


class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)


class MatkulOut(MatkulIn):
    id: int


@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah(matkul: MatkulIn):
    for m in DATA:
        if m["kode"] == matkul.kode:
            raise HTTPException(
                status_code=409,
                detail="Kode mata kuliah sudah ada"
            )

    baru = {
        "id": len(DATA) + 1,
        **matkul.model_dump()
    }

    DATA.append(baru)
    return baru

@app.put("/matkul/{kode}")
def ubah(kode: str, matkul: MatkulIn):
    for i, m in enumerate(DATA):
        if m["kode"] == kode:
            for data in DATA:
                if data["kode"] == matkul.kode and data["kode"] != kode:
                    raise HTTPException(
                        status_code=409,
                        detail="Kode mata kuliah sudah ada"
                    )

            DATA[i] = matkul.model_dump()
            return DATA[i]

    raise HTTPException(
        status_code=404,
        detail="Mata kuliah tidak ditemukan"
    )

@app.delete("/matkul/{kode}", status_code=204)
def hapus(kode: str):
    for i, m in enumerate(DATA):
        if m["kode"] == kode:
            DATA.pop(i)
            return Response(status_code=204)

    raise HTTPException(
        status_code=404,
        detail="Mata kuliah tidak ditemukan"
    )
