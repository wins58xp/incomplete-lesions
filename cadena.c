/* Parte 32 de INVESTIGACION.md: el circuito ideal (sin ruido, sin presencia, premio siempre, sin actores), copia de circuito.scar.

     gcc -O3 -march=native -ffp-contract=off -o cadena cadena.c -lm
     ./cadena correr DESDE HASTA      # CSV: regla,reparto,falla,semilla,region,salud,precision,error
     ./cadena tiempo DESDE HASTA      # segunda ronda (C8 a C10)
     ./cadena cotejo                  # para comparar con `circuito cadena cotejo` (200 ensayos y un ensayo sin premio)
   regla 0 TD, 1 MC. reparto 0 con dueño (posición % 4), 1 compartido (las cuatro ven todo, con 0,5).
   falla 0 por pasos, 1 por ensayos enteros. */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
enum { R = 4, T = 25, LUZ = 5, PREMIO = 20, L = T - LUZ };
static uint64_t mezclar(uint64_t h) {
  h ^= h >> 33; h *= 18397679294719823053ULL; h ^= h >> 33; h *= 14181476777654086739ULL; return h ^ (h >> 33);
}
static int turno(int s, int b, int n) {
  uint64_t h = 14695981039346656037ULL, v[3] = {(uint64_t)s, (uint64_t)b, (uint64_t)n};
  for (int i = 0; i < 3; i++) h = (h ^ v[i]) * 1099511628211ULL;
  return (int)((mezclar(h) >> 32) % 4);
}
static int esta(int s, int k, int n, int salud, int falla) {
  if (salud >= 4) return 1;
  return falla ? turno(s, 100 + k, n / T) < salud : turno(s, 2 + k, n) < salud;
}
static float w[R][L];
static int ve(int k, int p, int reparto) { return reparto || p % R == k; }
static void ensayo(int s, int e, const int *salud, int regla, int reparto, int falla, int omitir, int aprende, float tasa, float *v, float *d, float *r) {
  float x = reparto ? 0.5f : 1.0f;
  int est[T][R];
  static float v_ant; static int est_ant[R];
  if (e == 0) { v_ant = 0; for (int k = 0; k < R; k++) est_ant[k] = 1; }
  for (int t = 0; t < T; t++) {
    int n = e * T + t, p = t - LUZ;
    v[t] = 0;
    for (int k = 0; k < R; k++) {
      est[t][k] = salud[k] > 0 && esta(s, k, n, salud[k], falla);
      if (est[t][k] && p >= 0 && ve(k, p, reparto)) v[t] += w[k][p] * x;
    }
    r[t] = t == PREMIO && !omitir ? 1.0f : 0.0f;
    d[t] = r[t] + v[t] - v_ant;
    if (aprende && regla == 0 && p >= 1)
      for (int k = 0; k < R; k++) if (est[t][k] && est_ant[k] && ve(k, p - 1, reparto)) w[k][p - 1] += tasa * d[t] * x;
    if (aprende && regla == 0 && t == 0 && e > 0)
      for (int k = 0; k < R; k++) if (est[t][k] && est_ant[k] && ve(k, L - 1, reparto)) w[k][L - 1] += tasa * d[t] * x;
    v_ant = v[t]; memcpy(est_ant, est[t], sizeof est_ant);
  }
  if (aprende && regla == 1) {
    float g = 0;
    for (int t = T - 1; t >= 0; t--) {
      int p = t - LUZ;
      if (p >= 0) for (int k = 0; k < R; k++) if (est[t][k] && ve(k, p, reparto)) w[k][p] += tasa * (g - v[t]) * x;
      g += r[t];
    }
  }
}
static double precision(const float *d) {
  double s = 0;
  for (int t = LUZ + 1; t < T; t++) s += fabs(d[t]);
  return s > 1e-6 ? fabs(d[PREMIO]) / s : 0;
}
int main(int c, char **a) {
  float v[T], d[T], r[T];
  if (c == 2 && !strcmp(a[1], "cotejo")) {
    for (int regla = 0; regla < 2; regla++) for (int rep = 0; rep < 2; rep++) for (int s = 0; s < 2; s++) for (int k = 0; k < R; k++) for (int q = 0; q < 4; q++) {
      int sal[R] = {4, 4, 4, 4}; sal[k] = q; memset(w, 0, sizeof w);
      for (int e = 0; e < 200; e++) ensayo(s, e, sal, regla, rep, 0, 0, 1, 0.1f, v, d, r);
      ensayo(s, 200, sal, regla, rep, 0, 1, 1, 0.1f, v, d, r);
      printf("%d,%d,%d,%d,%d,%.6f\n", regla, rep, s, k + 1, q, precision(d));
    }
    return 0;
  }
  if (c == 4 && !strcmp(a[1], "tiempo")) {                  /* segunda ronda: C8 y C9 (compartido, tasa 0,1) y C10 (con dueño, tasa 0,01) */
    static const int E[5] = {200, 1000, 4000, 16000, 64000};
    puts("regla,reparto,tasa,ensayos,semilla,region,salud,precision");
    for (int i = 0; i < 3; i++) for (int s = atoi(a[2]); s < atoi(a[3]); s++) for (int k = i < 2 ? 3 : 0; k < R; k++) for (int q = 0; q < (i < 2 ? 3 : 4); q += i < 2 ? 2 : 1) {
      int sal[R] = {4, 4, 4, 4}, e = 0, regla = i == 1, rep = i < 2; sal[k] = q; memset(w, 0, sizeof w);
      float tasa = i < 2 ? 0.1f : 0.01f;
      for (int j = 0; j < (i < 2 ? 5 : 1); j++) {
        int hasta = i < 2 ? E[j] : 40000;
        for (; e < hasta; e++) ensayo(s, e, sal, regla, rep, 0, 0, 1, tasa, v, d, r);
        double p = 0;
        for (int f = 0; f < 200; f++) { ensayo(s, 100000 + f, sal, regla, rep, 0, 1, 0, 0, v, d, r); p += precision(d) / 200; }
        printf("%d,%d,%g,%d,%d,%d,%d,%.6f\n", regla, rep, tasa, hasta, s, k + 1, q, p);
      }
    }
    return 0;
  }
  if (c != 4) return 1;
  puts("regla,reparto,falla,semilla,region,salud,precision,error");
  static const int V[4][3] = {{0, 0, 0}, {1, 0, 0}, {0, 1, 0}, {0, 0, 1}};
  for (int i = 0; i < 4; i++) for (int s = atoi(a[2]); s < atoi(a[3]); s++) for (int k = 0; k < R; k++) for (int q = 0; q < 5; q++) {
    int sal[R] = {4, 4, 4, 4}; sal[k] = q; memset(w, 0, sizeof w);
    for (int e = 0; e < 4000; e++) ensayo(s, e, sal, V[i][0], V[i][1], V[i][2], 0, 1, 0.1f, v, d, r);
    double p = 0, er = 0;                                  /* pesos quietos: 200 ensayos sin premio */
    for (int e = 0; e < 200; e++) {
      ensayo(s, 4000 + e, sal, V[i][0], V[i][1], V[i][2], 1, 0, 0, v, d, r);
      p += precision(d) / 200;
      for (int t = 0; t < T; t++) { double g = t >= LUZ && t < PREMIO; er += (v[t] - g) * (v[t] - g) / T / 200; }
    }
    printf("%d,%d,%d,%d,%d,%d,%.6f,%.6f\n", V[i][0], V[i][1], V[i][2], s, k + 1, q, p, er);
  }
  return 0;
}
