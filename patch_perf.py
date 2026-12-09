#!/usr/bin/env python3
# Uso: python3 patch_perf.py runtime/platform/android.c
import sys
p = sys.argv[1]
s = open(p).read()
edits = []

# 1) variable para temperatura de bateria (respaldo)
edits.append((
'static char g_tzone[96];  // a readable SoC / CPU temperature (most aren\'t readable by apps)',
'static char g_tzone[96];  // a readable SoC / CPU temperature (most aren\'t readable by apps)\n'
'static char g_btemp[96];  // fallback: battery temperature (tenths of a degree C)'))

# 2) find_sources: respaldo con la bateria
edits.append((
'    fprintf(stderr, "[perf] %d CPU clusters, temperature from %s\\n", g_npolicy, g_tzone[0] ? g_tzone : "(none readable)");',
'    if (!g_tzone[0]) {\n'
'        const char *bp = "/sys/class/power_supply/battery/temp";\n'
'        uint64_t bv = read_u64(bp);\n'
'        if (bv > 0 && bv < 1000) snprintf(g_btemp, sizeof g_btemp, "%s", bp);\n'
'    }\n'
'    fprintf(stderr, "[perf] %d CPU clusters, temperature from %s\\n", g_npolicy, g_tzone[0] ? g_tzone : g_btemp[0] ? g_btemp : "(none readable)");'))

# 3) cpu%: ya no imprimir n/a (se reemplaza por proc= al final)
edits.append((
'        if (!nc) { o = 0; out[0] = 0; ADD(" cpu%%=n/a"); }\n    } else ADD(" cpu%%=n/a");',
'        if (!nc) { o = 0; out[0] = 0; }\n    }'))

# 4) mhz con etiqueta de policy
edits.append((
'    for (int i = 0; i < g_npolicy; i++) ADD("%s%u", i ? " " : "", (unsigned)(read_u64(g_policy[i]) / 1000));',
'    for (int i = 0; i < g_npolicy; i++) {\n'
'        const char *pn = strstr(g_policy[i], "policy");\n'
'        ADD("%sp%d:%u", i ? " " : "", pn ? atoi(pn + 6) : i, (unsigned)(read_u64(g_policy[i]) / 1000));\n'
'    }'))

# 5) temperatura: SoC o, si no hay, bateria
edits.append((
'    if (g_tzone[0]) ADD(" temp=%.0fC", read_u64(g_tzone) / 1000.0);',
'    if (g_tzone[0]) ADD(" temp=%.0fC", read_u64(g_tzone) / 1000.0);\n'
'    else if (g_btemp[0]) ADD(" batt=%.1fC", read_u64(g_btemp) / 10.0);'))

# 6) hilo que presenta (marcado con *) y suma de CPU del proceso
edits.append((
'    long hz = sysconf(_SC_CLK_TCK);',
'    long hz = sysconf(_SC_CLK_TCK);\n'
'    int self_tid = (int)gettid();\n'
'    double sum_pct = 0;'))
edits.append((
'                float pct = (float)((double)(ticks - g_pd_prev[k].ticks) / hz / dt * 100.0);',
'                float pct = (float)((double)(ticks - g_pd_prev[k].ticks) / hz / dt * 100.0);\n'
'                sum_pct += pct;'))
edits.append((
'                    memcpy(top[t].name, lp + 1, L), top[t].name[L] = 0, top[t].pct = pct;',
'                    memcpy(top[t].name, lp + 1, L), top[t].name[L] = 0, top[t].pct = pct;\n'
'                    if (tid == self_tid) { size_t nl = strlen(top[t].name); if (nl > 14) nl = 14; top[t].name[nl] = \'*\'; top[t].name[nl + 1] = 0; }'))
edits.append((
'    ADD("]");\n#undef ADD',
'    ADD("]");\n'
'    if (dt > 0) ADD(" proc=%.0f%%", sum_pct);  // process CPU, in % of ONE core (sum of all its threads)\n'
'#undef ADD'))

for old, new in edits:
    n = s.count(old)
    if n != 1:
        print("ERROR: esperaba 1 coincidencia y hay %d para:\n%s" % (n, old[:90]))
        sys.exit(1)
    s = s.replace(old, new)
open(p, 'w').write(s)
print("OK: %d cambios aplicados a %s" % (len(edits), p))
