/* Partes 32 (C6, C7 y C11) y 33 (T3 y T4) de INVESTIGACION.md: la red de 10 módulos de tercero.scar, copiada en C.

     gcc -O3 -march=native -o red10 red10.c -lm
     ./red10 cotejo                 # medidas de unos casos, para comparar con corrida_tercero/tercero_resultados.csv
     ./red10 tiempo DESDE HASTA     # parte 33: ganancia de la red sana, con todos muertos y con todos a la mitad, según los episodios
     ./red10 tiempo_largo DESDE HASTA   # segunda ronda (T6)
     ./red10 control DESDE HASTA   # parte 32, después de ver C7: compartida con MC
     ./red10 dueno DESDE HASTA      # parte 32: predecir el premio (siempre llega, sin lamer), reloj en casilleros de 2 pasos */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
enum { NM = 10, NU = 6, T = 20, SEN = 2, MAXE = 40 };
static const double PREMIO[4] = {1.0, 0.6, 0.3, 0.0};
static const int RET[4] = {8, 11, 14, 0};
static int NE = 17, casilleros = 0, dueno = 0;           /* entradas; reloj de la parte 32 */
static double F_ACTOR = 0.5;
typedef struct { double w[NM][NU][MAXE], b[NM][NU], v[NM][NU], a[NM][NU], sv, sa; } Red;
static uint64_t hash4(uint64_t a, uint64_t b, uint64_t c, uint64_t d) {
  uint64_t h = 14695981039346656037ULL, v[4] = {a, b, c, d};
  for (int i = 0; i < 4; i++) h = (h ^ v[i]) * 1099511628211ULL;
  h ^= h >> 33; h *= 18397679294719823053ULL; h ^= h >> 33; h *= 14181476777654086739ULL; return h ^ (h >> 33);
}
static double uni(int a, int b, int c, int d) { return (double)(hash4(a, b, c, d) >> 11) / 9007199254740992.0; }
static inline double th(double z) { double t = exp(-2 * fabs(z)), r = (1 - t) / (1 + t); return z < 0 ? -r : r; }
static inline double sigm(double z) { if (z >= 0) return 1 / (1 + exp(-z)); double e = exp(z); return e / (1 + e); }
static double CAMP[T][10];
static void entradas(int sen, int t, const int *lam, double *x) {
  memset(x, 0, sizeof(double) * MAXE);
  if (casilleros) { if (t >= SEN) x[4 * ((t - SEN) / 2) + sen] = 1; return; }
  if (t >= SEN) { x[sen] = 1; for (int i = 0; i < 10; i++) x[4 + i] = CAMP[t][i]; }
  for (int q = 0; q < 3; q++) if (t - 1 - q >= 0 && lam[t - 1 - q]) x[14 + q] = 1;
}
static void iniciar(int s, Red *r) {
  memset(r, 0, sizeof *r);
  int tam = NE + 3;
  for (int k = 0; k < NM; k++) for (int u = 0; u < NU; u++) {
    int b = (k * NU + u) * tam;
    for (int i = 0; i < NE; i++) r->w[k][u][i] = casilleros && dueno && i / 4 != k ? 0 : 2 * uni(s, 5, b + i, 0) - 1;
    r->v[k][u] = 0.2 * uni(s, 5, b + NE + 1, 0) - 0.1; r->a[k][u] = 0.2 * uni(s, 5, b + NE + 2, 0) - 0.1;
  }
}
static double adelante(const Red *r, const double *x, const int *pres, double *pi, double h[NM][NU]) {
  double v = r->sv, a = r->sa;
  for (int k = 0; k < NM; k++) for (int u = 0; u < pres[k]; u++) {
    double z = r->b[k][u];
    for (int i = 0; i < NE; i++) z += r->w[k][u][i] * x[i];
    double q = th(z); if (h) h[k][u] = q;
    v += r->v[k][u] * q; a += r->a[k][u] * q;
  }
  if (pi) *pi = sigm(a);
  return v;
}
static void presentes(int s, const int *salud, int forma, int n, int *pres) {
  for (int k = 0; k < NM; k++) pres[k] = salud[k] >= 4 ? NU : salud[k] <= 0 ? 0 : forma ? salud[k] * NU / 4 : (int)((hash4(s, 10 + k, n, 0) >> 32) % 4) < salud[k] ? NU : 0;
}
typedef struct { double x[T][MAXE], r[T], v[T]; int p[T][NM], lam[T]; } Ep;
static void jugar(int s, const Red *r, const int *salud, int forma, int sen, int rama, int e, int paso0, Ep *E, int pav, int omitir) {
  memset(E->lam, 0, sizeof E->lam);
  for (int t = 0; t < T; t++) {
    double pi;
    entradas(sen, t, E->lam, E->x[t]); presentes(s, salud, forma, paso0 + t, E->p[t]);
    E->v[t] = adelante(r, E->x[t], E->p[t], &pi, 0);
    E->r[t] = 0;
    if (pav) { if (sen < 3 && t == SEN + RET[sen] && !omitir) E->r[t] = PREMIO[sen]; continue; }
    int l = uni(s, rama, e, t) < pi;
    if (sen < 3 && t == SEN + RET[sen]) for (int q = t - 3; q < t; q++) if (E->lam[q]) E->r[t] = PREMIO[sen];
    if (l) E->r[t] -= 0.05;
    E->lam[t] = l;
  }
}
static void entrenar(int s, Red *r, const int *salud, int forma, int td, int total, int pav) {
  Ep E; int corte = total - total / 4;
  for (int e = 0; e < total; e++) {
    int sen = (int)(uni(s, 0, e, 0) * 4);
    jugar(s, r, salud, forma, sen, 1, e, e * T, &E, pav, 0);
    double tasa = e < corte ? 0.02 : 0.02 * ((double)(total - e) / (total - corte)), g = 0, gs[T];
    for (int t = T - 1; t >= 0; t--) { g += E.r[t]; gs[t] = g; }
    for (int t = 0; t < T; t++) {
      double h[NM][NU], pi, v = adelante(r, E.x[t], E.p[t], &pi, h), d;
      if (td) d = E.r[t] + (t < T - 1 ? adelante(r, E.x[t + 1], E.p[t + 1], 0, 0) : 0) - v; else d = gs[t] - v;
      double ga = pav ? 0 : F_ACTOR * (E.lam[t] - pi);
      for (int k = 0; k < NM; k++) for (int u = 0; u < E.p[t][k]; u++) {
        double q = h[k][u], c = tasa * (d * (r->v[k][u] + ga * r->a[k][u]) * (1 - q * q));
        if (casilleros && dueno) { for (int i = 4 * k; i < 4 * k + 4 && i < NE; i++) r->w[k][u][i] += c * E.x[t][i]; }
        else for (int i = 0; i < NE; i++) r->w[k][u][i] += c * E.x[t][i];
        r->b[k][u] += c; r->v[k][u] += tasa * d * q; r->a[k][u] += tasa * d * ga * q;
      }
      r->sv += tasa * d; r->sa += tasa * d * ga;
    }
  }
}
static double ganancia(int s, const Red *r, const int *salud, int forma, int total) {
  Ep E; double g = 0;
  for (int n = 0; n < 400; n++) { jugar(s, r, salud, forma, n % 4, 3, n, total * T + n * T, &E, 0, 0); for (int t = 0; t < T; t++) g += E.r[t]; }
  return g / 400;
}
static void precisiones(int s, const Red *r, const int *salud, int total, double *pr) {
  Ep E; double z[3] = {0};
  for (int n = 0; n < 1200; n++) {
    int sen = n % 3; double suma = 0, en = 0;
    jugar(s, r, salud, 0, sen, 3, n, total * T + n * T, &E, 1, 1);
    for (int t = SEN + 1; t < T; t++) { double d = fabs((t < T - 1 ? E.v[t + 1] : 0) - E.v[t]); suma += d; if (t == SEN + RET[sen]) en = d; }
    z[sen] += suma > 0 ? en / suma : 0;
  }
  for (int i = 0; i < 3; i++) pr[i] = z[i] / 400;
}
static void llenar(int *s, int v) { for (int k = 0; k < NM; k++) s[k] = v; }
int main(int c, char **a) {
  static Red r; int sal[NM];
  for (int t = SEN; t < T; t++) for (int i = 0; i < 10; i++) { double d = t - SEN - 2.0 * i; CAMP[t][i] = exp(-d * d / 4.5); }
  if (c == 2) {
    for (int td = 0; td < 2; td++) for (int j = 0; j < 6; j++) {
      static const int V[6] = {4, 0, 2, 2, 4, 0}, F[6] = {0, 0, 0, 1, 0, 0};
      int s = j > 3 ? 7 : 0; llenar(sal, V[j]);
      iniciar(s, &r); entrenar(s, &r, sal, F[j], td, 8000, 0);
      printf("%s,%d,%s,%d,%.6f\n", td ? "TD" : "MC", s, V[j] == 2 ? (F[j] ? "aten" : "inter") : "todo", V[j] == 4 ? 1023 : 0, ganancia(s, &r, sal, F[j], 8000));
    }
    return 0;
  }
  int d0 = atoi(a[2]), d1 = atoi(a[3]);
  if (!strncmp(a[1], "tiempo", 6)) {                       /* tiempo_largo: solo TD con 128.000 episodios (T6) */
    int largo = !strcmp(a[1], "tiempo_largo");
    puts("regla,episodios,semilla,sana,muerta,mitad,muerta_congelada,mitad_congelada");
    static const int EP[7] = {1000, 2000, 4000, 8000, 16000, 32000, 128000};
    for (int i = largo ? 6 : 0; i < (largo ? 7 : 6); i++) for (int s = d0; s < d1; s++) for (int td = largo; td < 2; td++) {
      int san[NM], mit[NM], mue[NM]; llenar(san, 4); llenar(mit, 2); llenar(mue, 0);
      iniciar(s, &r); entrenar(s, &r, san, 0, td, EP[i], 0);
      double g0 = ganancia(s, &r, san, 0, EP[i]), ac = ganancia(s, &r, mit, 1, EP[i]), mc = ganancia(s, &r, mue, 0, EP[i]);
      iniciar(s, &r); entrenar(s, &r, mue, 0, td, EP[i], 0); double m0 = ganancia(s, &r, mue, 0, EP[i]);
      iniciar(s, &r); entrenar(s, &r, mit, 1, td, EP[i], 0); double a0 = ganancia(s, &r, mit, 1, EP[i]);
      printf("%s,%d,%d,%.6f,%.6f,%.6f,%.6f,%.6f\n", td ? "TD" : "MC", EP[i], s, g0, m0, a0, mc, ac); fflush(stdout);
    }
    return 0;
  }
  casilleros = 1; NE = 40;
  puts("dueno,regla,episodios,semilla,modulo,salud,senal_0,senal_1,senal_2");
  static const int V[6][3] = {{1, 1, 8000}, {1, 0, 8000}, {0, 1, 8000}, {0, 1, 1000}, {0, 1, 32000}, {0, 0, 8000}};   /* dueño, TD, episodios */
  int control = !strcmp(a[1], "control");                /* posterior: compartida con MC */
  for (int i = control ? 5 : 0; i < (control ? 6 : 5); i++) for (int s = d0; s < d1; s++) {
    dueno = V[i][0];
    for (int m = -1; m < 6; m++) for (int q = 0; q < 3; q += 2) {
      if (m == 0 || (m < 0 && q)) continue;
      double p[3]; llenar(sal, 4); if (m > 0) sal[m] = q;
      iniciar(s, &r); entrenar(s, &r, sal, 0, V[i][1], V[i][2], 1); precisiones(s, &r, sal, V[i][2], p);
      printf("%d,%s,%d,%d,%d,%d,%.6f,%.6f,%.6f\n", dueno, V[i][1] ? "TD" : "MC", V[i][2], s, m, m < 0 ? 4 : q, p[0], p[1], p[2]); fflush(stdout);
    }
  }
  return 0;
}
