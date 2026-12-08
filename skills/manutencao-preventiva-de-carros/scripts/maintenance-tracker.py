#!/usr/bin/env python3
"""Rastreador de manutenção preventiva de veículos.

Guarda o histórico em JSON e calcula o que está vencido ou próximo de vencer
pelo critério "km OU tempo, o que ocorrer primeiro".

Uso:
  maintenance-tracker.py init --veiculo "Onix 1.0 Turbo 2022" --km 45000 [--km-mes 1000] [--severo]
  maintenance-tracker.py km 47200
  maintenance-tracker.py add oleo --km 45000 --data 2026-11-10 [--custo 320] [--obs "0W-20 dexos"]
  maintenance-tracker.py status
  maintenance-tracker.py cronograma [--meses 24]
  maintenance-tracker.py historico
  maintenance-tracker.py itens
  maintenance-tracker.py intervalo oleo --km 5000 --meses 6

Arquivo de dados: ./manutencao.json (ou --arquivo CAMINHO).
Os intervalos padrão são referências genéricas: ajuste-os ao manual do veículo
com o comando "intervalo".
"""
import argparse
import json
import sys
from datetime import date, datetime
from pathlib import Path

# item: (descrição, km, meses). None = sem critério naquele eixo.
INTERVALOS_PADRAO = {
    "oleo": ("Óleo do motor + filtro de óleo", 10000, 12),
    "filtro_ar": ("Filtro de ar do motor", 20000, 12),
    "filtro_combustivel": ("Filtro de combustível", 20000, 24),
    "filtro_cabine": ("Filtro de cabine (ar-condicionado)", 10000, 12),
    "velas": ("Velas de ignição", 40000, 48),
    "arrefecimento": ("Fluido de arrefecimento", 40000, 24),
    "fluido_freio": ("Fluido de freio", 40000, 24),
    "pastilhas": ("Pastilhas de freio (inspeção/troca)", 30000, None),
    "direcao": ("Fluido da direção hidráulica", 60000, 36),
    "cambio": ("Fluido do câmbio automático/CVT", 60000, 48),
    "correia_dentada": ("Correia dentada + tensor", 80000, 60),
    "correia_acessorios": ("Correia de acessórios", 60000, 48),
    "rodizio": ("Rodízio de pneus", 10000, 6),
    "alinhamento": ("Alinhamento e balanceamento", 10000, 12),
    "bateria": ("Bateria 12 V (teste/troca)", None, 36),
    "palhetas": ("Palhetas do limpador", None, 12),
    "ar_condicionado": ("Higienização do ar-condicionado", None, 12),
    "revisao": ("Revisão periódica", 10000, 12),
}
# Itens cujo intervalo cai pela metade em uso severo.
SEVERO_METADE = {"oleo", "filtro_ar", "filtro_cabine", "filtro_combustivel"}
ALERTA_KM = 1000
ALERTA_DIAS = 30


def hoje():
    return date.today()


def parse_data(s):
    return datetime.strptime(s, "%Y-%m-%d").date()


def soma_meses(d, meses):
    total = d.month - 1 + meses
    ano, mes = d.year + total // 12, total % 12 + 1
    dias = [31, 29 if ano % 4 == 0 and (ano % 100 != 0 or ano % 400 == 0) else 28,
            31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    return date(ano, mes, min(d.day, dias[mes - 1]))


def carregar(caminho):
    if not caminho.exists():
        sys.exit(f"Arquivo {caminho} não existe. Rode 'init' primeiro.")
    return json.loads(caminho.read_text(encoding="utf-8"))


def salvar(caminho, dados):
    caminho.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")


def intervalo_efetivo(dados, item):
    desc, km, meses = dados["intervalos"][item]
    if dados.get("severo") and item in SEVERO_METADE:
        km = km // 2 if km else km
        meses = max(1, meses // 2) if meses else meses
    return desc, km, meses


def ultimo_registro(dados, item):
    regs = [r for r in dados["historico"] if r["item"] == item]
    return max(regs, key=lambda r: (r["data"], r["km"])) if regs else None


def situacao(dados, item):
    """Retorna dict com próximo km/data e status do item."""
    desc, km_int, meses_int = intervalo_efetivo(dados, item)
    ult = ultimo_registro(dados, item)
    res = {"item": item, "desc": desc, "ultimo": ult, "prox_km": None, "prox_data": None}
    if not ult:
        res["status"] = "SEM REGISTRO"
        return res
    if km_int:
        res["prox_km"] = ult["km"] + km_int
    if meses_int:
        res["prox_data"] = soma_meses(parse_data(ult["data"]), meses_int)
    falta_km = res["prox_km"] - dados["km_atual"] if res["prox_km"] is not None else None
    falta_dias = (res["prox_data"] - hoje()).days if res["prox_data"] else None
    res["falta_km"], res["falta_dias"] = falta_km, falta_dias
    if (falta_km is not None and falta_km <= 0) or (falta_dias is not None and falta_dias <= 0):
        res["status"] = "VENCIDO"
    elif (falta_km is not None and falta_km <= ALERTA_KM) or (
            falta_dias is not None and falta_dias <= ALERTA_DIAS):
        res["status"] = "PRÓXIMO"
    else:
        res["status"] = "EM DIA"
    return res


def data_estimada(dados, s):
    """Data em que o item vence, considerando km/mês e o critério de tempo."""
    candidatas = []
    if s["prox_data"]:
        candidatas.append(s["prox_data"])
    km_mes = dados.get("km_mes")
    if s["prox_km"] is not None and km_mes:
        dias = max(0, round((s["prox_km"] - dados["km_atual"]) / km_mes * 30.4))
        candidatas.append(date.fromordinal(hoje().toordinal() + dias))
    return min(candidatas) if candidatas else None


def cmd_init(a):
    if a.arquivo.exists() and not a.forcar:
        sys.exit(f"{a.arquivo} já existe. Use --forcar para sobrescrever.")
    salvar(a.arquivo, {
        "veiculo": a.veiculo, "km_atual": a.km, "km_mes": a.km_mes, "severo": a.severo,
        "intervalos": {k: list(v) for k, v in INTERVALOS_PADRAO.items()}, "historico": [],
    })
    print(f"Criado {a.arquivo} para {a.veiculo} ({a.km} km).")


def cmd_km(a):
    d = carregar(a.arquivo)
    d["km_atual"] = a.valor
    salvar(a.arquivo, d)
    print(f"Km atual: {a.valor}")


def cmd_add(a):
    d = carregar(a.arquivo)
    if a.item not in d["intervalos"]:
        sys.exit(f"Item desconhecido: {a.item}. Veja 'itens' ou crie com 'intervalo'.")
    km = a.km if a.km is not None else d["km_atual"]
    data = a.data or hoje().isoformat()
    parse_data(data)
    d["historico"].append({"item": a.item, "km": km, "data": data,
                           "custo": a.custo, "obs": a.obs or ""})
    d["km_atual"] = max(d["km_atual"], km)
    salvar(a.arquivo, d)
    print(f"Registrado: {d['intervalos'][a.item][0]} em {data}, {km} km.")


def cmd_status(a):
    d = carregar(a.arquivo)
    uso = "severo" if d.get("severo") else "normal"
    print(f"{d['veiculo']} — {d['km_atual']} km — uso {uso} — {hoje().isoformat()}\n")
    ordem = {"VENCIDO": 0, "PRÓXIMO": 1, "SEM REGISTRO": 2, "EM DIA": 3}
    sits = sorted((situacao(d, i) for i in d["intervalos"]), key=lambda s: ordem[s["status"]])
    print(f"{'STATUS':<13}{'ITEM':<40}{'PRÓX. KM':>10}  {'PRÓX. DATA':<11}")
    for s in sits:
        pk = str(s["prox_km"]) if s["prox_km"] is not None else "-"
        pd = s["prox_data"].isoformat() if s["prox_data"] else "-"
        print(f"{s['status']:<13}{s['desc']:<40}{pk:>10}  {pd:<11}")
    atrasados = [s for s in sits if s["status"] == "VENCIDO"]
    print(f"\n{len(atrasados)} item(ns) vencido(s).")


def cmd_cronograma(a):
    d = carregar(a.arquivo)
    limite = soma_meses(hoje(), a.meses)
    linhas = []
    for i in d["intervalos"]:
        s = situacao(d, i)
        if s["status"] == "SEM REGISTRO":
            continue
        quando = data_estimada(d, s)
        if quando and quando <= limite:
            linhas.append((max(quando, hoje()), s))
    print(f"Cronograma dos próximos {a.meses} meses — {d['veiculo']}\n")
    if not d.get("km_mes"):
        print("(km/mês não informado: só o critério de tempo foi usado)\n")
    for quando, s in sorted(linhas, key=lambda x: x[0]):
        pk = f"{s['prox_km']} km" if s["prox_km"] is not None else "-"
        marca = " [VENCIDO]" if s["status"] == "VENCIDO" else ""
        print(f"{quando.isoformat()}  {s['desc']:<40}{pk:>12}{marca}")
    sem = [d["intervalos"][i][0] for i in d["intervalos"] if not ultimo_registro(d, i)]
    if sem:
        print("\nSem registro (informar última execução):")
        for x in sem:
            print(f"  - {x}")


def cmd_historico(a):
    d = carregar(a.arquivo)
    total = 0.0
    print(f"Histórico — {d['veiculo']}\n")
    for r in sorted(d["historico"], key=lambda r: (r["data"], r["km"])):
        custo = f"R$ {r['custo']:.2f}" if r.get("custo") is not None else "-"
        total += r.get("custo") or 0
        print(f"{r['data']}  {r['km']:>7} km  {d['intervalos'][r['item']][0]:<40}{custo:>12}  {r['obs']}")
    print(f"\nTotal registrado: R$ {total:.2f}")


def cmd_itens(a):
    d = carregar(a.arquivo)
    for k, (desc, km, meses) in d["intervalos"].items():
        print(f"{k:<20}{desc:<40}{km or '-':>8} km  {meses or '-':>3} meses")


def cmd_intervalo(a):
    d = carregar(a.arquivo)
    atual = d["intervalos"].get(a.item, [a.descricao or a.item, None, None])
    d["intervalos"][a.item] = [a.descricao or atual[0],
                               a.km if a.km is not None else atual[1],
                               a.meses if a.meses is not None else atual[2]]
    salvar(a.arquivo, d)
    print(f"{a.item}: {d['intervalos'][a.item]}")


def main():
    p = argparse.ArgumentParser(description="Rastreador de manutenção preventiva")
    p.add_argument("--arquivo", type=Path, default=Path("manutencao.json"))
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("init", help="cria o arquivo do veículo")
    s.add_argument("--veiculo", required=True)
    s.add_argument("--km", type=int, required=True)
    s.add_argument("--km-mes", type=int, help="média de km rodados por mês")
    s.add_argument("--severo", action="store_true", help="uso severo")
    s.add_argument("--forcar", action="store_true")
    s.set_defaults(f=cmd_init)

    s = sub.add_parser("km", help="atualiza o km atual")
    s.add_argument("valor", type=int)
    s.set_defaults(f=cmd_km)

    s = sub.add_parser("add", help="registra um serviço realizado")
    s.add_argument("item")
    s.add_argument("--km", type=int)
    s.add_argument("--data", help="AAAA-MM-DD (padrão: hoje)")
    s.add_argument("--custo", type=float)
    s.add_argument("--obs")
    s.set_defaults(f=cmd_add)

    sub.add_parser("status", help="vencidos, próximos e em dia").set_defaults(f=cmd_status)

    s = sub.add_parser("cronograma", help="próximos serviços por data estimada")
    s.add_argument("--meses", type=int, default=12)
    s.set_defaults(f=cmd_cronograma)

    sub.add_parser("historico", help="relatório do histórico e custos").set_defaults(f=cmd_historico)
    sub.add_parser("itens", help="lista itens e intervalos").set_defaults(f=cmd_itens)

    s = sub.add_parser("intervalo", help="ajusta ou cria o intervalo de um item")
    s.add_argument("item")
    s.add_argument("--km", type=int)
    s.add_argument("--meses", type=int)
    s.add_argument("--descricao")
    s.set_defaults(f=cmd_intervalo)

    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
