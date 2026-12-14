import psycopg
from fastapi import FastAPI, HTTPException, Response
from app.db import connect
from app.models import Machine, MachineInput


app = FastAPI(title="Infrastructure Inventory API", version="1.0.0")

COLUMNS = "id, name, host(ip_address) AS ip_address, os_name, status, created_at"


@app.get("/health")
def health():
    try:
        with connect() as conn:
            conn.execute("SELECT 1")
    except psycopg.Error:
        raise HTTPException(503, "Database unavailable")

    return {"status": "ok"}


@app.get("/machines", response_model=list[Machine])
def list_machines():
    with connect() as conn:
        return conn.execute(
            f"SELECT {COLUMNS} FROM machines ORDER BY id"
        ).fetchall()


@app.get("/machines/{machine_id}", response_model=Machine)
def get_machine(machine_id: int):
    with connect() as conn:
        machine = conn.execute(
            f"SELECT {COLUMNS} FROM machines WHERE id = %s",
            (machine_id,)
        ).fetchone()

    if not machine:
        raise HTTPException(404, "Machine not found")

    return machine


@app.post("/machines", response_model=Machine, status_code=201)
def create_machine(data: MachineInput):
    try:
        with connect() as conn:
            return conn.execute(
                f"""
                INSERT INTO machines (name, ip_address, os_name, status)
                VALUES (%s, %s::inet, %s, %s)
                RETURNING {COLUMNS}
                """,
                (data.name, str(data.ip_address), data.os_name, data.status)
            ).fetchone()
    except psycopg.errors.UniqueViolation:
        raise HTTPException(409, "Name or IP already exists")


@app.put("/machines/{machine_id}", response_model=Machine)
def update_machine(machine_id: int, data: MachineInput):
    try:
        with connect() as conn:
            machine = conn.execute(
                f"""
                UPDATE machines
                SET name = %s, ip_address = %s::inet,
                    os_name = %s, status = %s
                WHERE id = %s
                RETURNING {COLUMNS}
                """,
                (data.name, str(data.ip_address), data.os_name,
                 data.status, machine_id)
            ).fetchone()
    except psycopg.errors.UniqueViolation:
        raise HTTPException(409, "Name or IP already exists")

    if not machine:
        raise HTTPException(404, "Machine not found")

    return machine


@app.delete("/machines/{machine_id}", status_code=204)
def delete_machine(machine_id: int):
    with connect() as conn:
        result = conn.execute(
            "DELETE FROM machines WHERE id = %s",
            (machine_id,)
        )

        if result.rowcount == 0:
            raise HTTPException(404, "Machine not found")

    return Response(status_code=204)
