from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(title="BSS Tender API Demo")

DUMMY_TENDERS = [
    {
        "kode": "DUMMY-001/2025",
        "nama_paket": "Pembangunan Rumah Sakit Tk. IV Asmir Kodam IV Diponegoro",
        "instansi": "Kementerian PUPR",
        "lokasi": "Semarang, Jawa Tengah",
        "nilai_pagu": 95000000000,
        "status": "Pengumuman",
        "sumber": "LPSE",
        "isNew": True,
        "link": "https://lpse.example.go.id/tender/1"
    },
    {
        "kode": "DUMMY-002/2025",
        "nama_paket": "Pengadaan Sistem Server Rumah Sakit",
        "instansi": "Kementerian Kesehatan",
        "lokasi": "Jakarta",
        "nilai_pagu": 5200000000,
        "status": "Evaluasi",
        "sumber": "LPSE",
        "isNew": False,
        "link": "https://lpse.example.go.id/tender/2"
    },
    {
        "kode": "DUMMY-003/2025",
        "nama_paket": "Tender Konstruksi Jalan Tol Jawa Barat",
        "instansi": "Kementerian PUPR",
        "lokasi": "Bandung, Jawa Barat",
        "nilai_pagu": 120000000000,
        "status": "Selesai",
        "sumber": "LPSE",
        "isNew": False,
        "link": "https://lpse.example.go.id/tender/3"
    },
]

@app.get("/api/tenders")
async def get_tenders():
    return JSONResponse(content=DUMMY_TENDERS)

@app.get("/health")
async def health():
    return {"status": "ok"}
