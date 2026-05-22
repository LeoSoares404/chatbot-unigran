def classificar_confianca(valor: float) -> dict:
    if valor >= 80:
        return {"label": "🟢 Alta", "cor": "green"}
    elif valor >= 50:
        return {"label": "🟡 Media", "cor": "orange"}
    else:
        return {"label": "🔴 Baixa", "cor": "red"}