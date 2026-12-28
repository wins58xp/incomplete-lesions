/* Partes 32 (C6, C7 y C11) y 33 (T3 y T4) de INVESTIGACION.md: la red de 10 módulos de third.scar, copiada en C.

     gcc -O3 -march=native -o network10 network10.c -lm
     ./network10 cotejo                 # medidas de unos casos, para comparar con corrida_tercero/tercero_resultados.csv
     ./network10 tiempo DESDE HASTA     # parte 33: ganancia de la red sana, con todos muertos y con todos a la mitad, según los episodios
     ./network10 tiempo_largo DESDE HASTA   # segunda ronda (T6)
     ./network10 control DESDE HASTA   # parte 32, después de ver C7: compartida con MC
     ./network10 dueno DESDE HASTA      # parte 32: predecir el premio (siempre llega, sin lamer), reloj en casilleros de 2 pasos */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
enum { NM = 10, NU = 6, T = 20, SEN = 2, MAXE = 40 };
static const double REWARD[4] = {1.0, 0.6, 0.3, 0.0};
static const int RET[4] = {8, 11, 14, 0};
static int NE = 17, slots = 0, owner = 0;           /* entradas; reloj de la parte 32 */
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
static void inputs(int sen, int t, const int *lam, double *x) {
  memset(x, 0, sizeof(double) * MAXE);
  if (slots) { if (t >= SEN) x[4 * ((t - SEN) / 2) + sen] = 1; return; }
  if (t >= SEN) { x[sen] = 1; for (int i = 0; i < 10; i++) x[4 + i] = CAMP[t][i]; }
  for (int q = 0; q < 3; q++) if (t - 1 - q >= 0 && lam[t - 1 - q]) x[14 + q] = 1;
}
static void begin(int s, Red *r) {
  memset(r, 0, sizeof *r);
  int size_ = NE + 3;
  for (int k = 0; k < NM; k++) for (int u = 0; u < NU; u++) {
    int b = (k * NU + u) * size_;
    for (int i = 0; i < NE; i++) r->w[k][u][i] = slots && owner && i / 4 != k ? 0 : 2 * uni(s, 5, b + i, 0) - 1;
    r->v[k][u] = 0.2 * uni(s, 5, b + NE + 1, 0) - 0.1; r->a[k][u] = 0.2 * uni(s, 5, b + NE + 2, 0) - 0.1;
  }
}
static double forward(const Red *r, const double *x, const int *pres, double *pi, double h[NM][NU]) {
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
static void present(int s, const int *health, int shape_, int n, int *pres) {
  for (int k = 0; k < NM; k++) pres[k] = health[k] >= 4 ? NU : health[k] <= 0 ? 0 : shape_ ? health[k] * NU / 4 : (int)((hash4(s, 10 + k, n, 0) >> 32) % 4) < health[k] ? NU : 0;
}
typedef struct { double x[T][MAXE], r[T], v[T]; int p[T][NM], lam[T]; } Ep;
static void play(int s, const Red *r, const int *health, int shape_, int sen, int branch, int e, int step0, Ep *E, int pav, int omitir) {
  memset(E->lam, 0, sizeof E->lam);
  for (int t = 0; t < T; t++) {
    double pi;
    inputs(sen, t, E->lam, E->x[t]); present(s, health, shape_, step0 + t, E->p[t]);
    E->v[t] = forward(r, E->x[t], E->p[t], &pi, 0);
    E->r[t] = 0;
    if (pav) { if (sen < 3 && t == SEN + RET[sen] && !omitir) E->r[t] = REWARD[sen]; continue; }
    int l = uni(s, branch, e, t) < pi;
    if (sen < 3 && t == SEN + RET[sen]) for (int q = t - 3; q < t; q++) if (E->lam[q]) E->r[t] = REWARD[sen];
    if (l) E->r[t] -= 0.05;
    E->lam[t] = l;
  }
}
static void train(int s, Red *r, const int *health, int shape_, int td, int total, int pav) {
  Ep E; int cut = total - total / 4;
  for (int e = 0; e < total; e++) {
    int sen = (int)(uni(s, 0, e, 0) * 4);
    play(s, r, health, shape_, sen, 1, e, e * T, &E, pav, 0);
    double rate = e < cut ? 0.02 : 0.02 * ((double)(total - e) / (total - cut)), g = 0, gs[T];
    for (int t = T - 1; t >= 0; t--) { g += E.r[t]; gs[t] = g; }
    for (int t = 0; t < T; t++) {
      double h[NM][NU], pi, v = forward(r, E.x[t], E.p[t], &pi, h), d;
      if (td) d = E.r[t] + (t < T - 1 ? forward(r, E.x[t + 1], E.p[t + 1], 0, 0) : 0) - v; else d = gs[t] - v;
      double ga = pav ? 0 : F_ACTOR * (E.lam[t] - pi);
      for (int k = 0; k < NM; k++) for (int u = 0; u < E.p[t][k]; u++) {
        double q = h[k][u], c = rate * (d * (r->v[k][u] + ga * r->a[k][u]) * (1 - q * q));
        if (slots && owner) { for (int i = 4 * k; i < 4 * k + 4 && i < NE; i++) r->w[k][u][i] += c * E.x[t][i]; }
        else for (int i = 0; i < NE; i++) r->w[k][u][i] += c * E.x[t][i];
        r->b[k][u] += c; r->v[k][u] += rate * d * q; r->a[k][u] += rate * d * ga * q;
      }
      r->sv += rate * d; r->sa += rate * d * ga;
    }
  }
}
static double gain(int s, const Red *r, const int *health, int shape_, int total) {
  Ep E; double g = 0;
  for (int n = 0; n < 400; n++) { play(s, r, health, shape_, n % 4, 3, n, total * T + n * T, &E, 0, 0); for (int t = 0; t < T; t++) g += E.r[t]; }
  return g / 400;
}
static void precisions(int s, const Red *r, const int *health, int total, double *pr) {
  Ep E; double z[3] = {0};
  for (int n = 0; n < 1200; n++) {
    int sen = n % 3; double total_ = 0, en = 0;
    play(s, r, health, 0, sen, 3, n, total * T + n * T, &E, 1, 1);
    for (int t = SEN + 1; t < T; t++) { double d = fabs((t < T - 1 ? E.v[t + 1] : 0) - E.v[t]); total_ += d; if (t == SEN + RET[sen]) en = d; }
    z[sen] += total_ > 0 ? en / total_ : 0;
  }
  for (int i = 0; i < 3; i++) pr[i] = z[i] / 400;
}
static void fill(int *s, int v) { for (int k = 0; k < NM; k++) s[k] = v; }
int main(int c, char **a) {
  static Red r; int out_[NM];
  for (int t = SEN; t < T; t++) for (int i = 0; i < 10; i++) { double d = t - SEN - 2.0 * i; CAMP[t][i] = exp(-d * d / 4.5); }
  if (c == 2) {
    for (int td = 0; td < 2; td++) for (int j = 0; j < 6; j++) {
      static const int V[6] = {4, 0, 2, 2, 4, 0}, F[6] = {0, 0, 0, 1, 0, 0};
      int s = j > 3 ? 7 : 0; fill(out_, V[j]);
      begin(s, &r); train(s, &r, out_, F[j], td, 8000, 0);
      printf("%s,%d,%s,%d,%.6f\n", td ? "TD" : "MC", s, V[j] == 2 ? (F[j] ? "aten" : "inter") : "todo", V[j] == 4 ? 1023 : 0, gain(s, &r, out_, F[j], 8000));
    }
    return 0;
  }
  int d0 = atoi(a[2]), d1 = atoi(a[3]);
  if (!strncmp(a[1], "tiempo", 6)) {                       /* tiempo_largo: solo TD con 128.000 episodios (T6) */
    int length = !strcmp(a[1], "tiempo_largo");
    puts("regla,episodios,semilla,sana,muerta,mitad,muerta_congelada,mitad_congelada");
    static const int EP[7] = {1000, 2000, 4000, 8000, 16000, 32000, 128000};
    for (int i = length ? 6 : 0; i < (length ? 7 : 6); i++) for (int s = d0; s < d1; s++) for (int td = length; td < 2; td++) {
      int san[NM], mit[NM], mue[NM]; fill(san, 4); fill(mit, 2); fill(mue, 0);
      begin(s, &r); train(s, &r, san, 0, td, EP[i], 0);
      double g0 = gain(s, &r, san, 0, EP[i]), ac = gain(s, &r, mit, 1, EP[i]), mc = gain(s, &r, mue, 0, EP[i]);
      begin(s, &r); train(s, &r, mue, 0, td, EP[i], 0); double m0 = gain(s, &r, mue, 0, EP[i]);
      begin(s, &r); train(s, &r, mit, 1, td, EP[i], 0); double a0 = gain(s, &r, mit, 1, EP[i]);
      printf("%s,%d,%d,%.6f,%.6f,%.6f,%.6f,%.6f\n", td ? "TD" : "MC", EP[i], s, g0, m0, a0, mc, ac); fflush(stdout);
    }
    return 0;
  }
  slots = 1; NE = 40;
  puts("dueno,regla,episodios,semilla,modulo,salud,senal_0,senal_1,senal_2");
  static const int V[6][3] = {{1, 1, 8000}, {1, 0, 8000}, {0, 1, 8000}, {0, 1, 1000}, {0, 1, 32000}, {0, 0, 8000}};   /* dueño, TD, episodios */
  int control = !strcmp(a[1], "control");                /* posterior: compartida con MC */
  for (int i = control ? 5 : 0; i < (control ? 6 : 5); i++) for (int s = d0; s < d1; s++) {
    owner = V[i][0];
    for (int m = -1; m < 6; m++) for (int q = 0; q < 3; q += 2) {
      if (m == 0 || (m < 0 && q)) continue;
      double p[3]; fill(out_, 4); if (m > 0) out_[m] = q;
      begin(s, &r); train(s, &r, out_, 0, V[i][1], V[i][2], 1); precisions(s, &r, out_, V[i][2], p);
      printf("%d,%s,%d,%d,%d,%d,%.6f,%.6f,%.6f\n", owner, V[i][1] ? "TD" : "MC", V[i][2], s, m, m < 0 ? 4 : q, p[0], p[1], p[2]); fflush(stdout);
    }
  }
  return 0;
}
