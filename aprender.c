/* Parte 33 de INVESTIGACION.md, T2: lo que conserva `fuerte` debilitado (la mitad de sus unidades) según cuánto se entrena.
   Usa la red de minusculas.c (la de modulos.scar) tal cual; solo cambia el número de pasos.

     gcc -O3 -march=native -o aprender aprender.c -lm
     ./aprender DESDE HASTA cortos    # segunda ronda (T5): 10, 25, 50 y 100 pasos
     ./aprender DESDE HASTA      # CSV: semilla,pasos,sana,muerta,desde_cero,congelada (precisión en la parte c) */
#define main main_minusculas
#include "minusculas.c"
#undef main
static void entrenar_n(Red *r, int forma, int oct, int mask, int pasos) {
  double g[K][U], h[K][U]; const double *otro[K];
  int corte = pasos - pasos / 4;
  for (int n = 0; n < pasos; n++) {
    for (int k = 0; k < K; k++) estado(forma, oct, mask, k, T[k][n], X[O[k][n]], g[k], &otro[k]);
    double err = adelante(r, X[n], g, otro, h) - Y[n], tasa = n < corte ? 0.05 : 0.05 * ((double)(pasos - n) / (pasos - corte)), te = tasa * err;
    for (int k = 0; k < K; k++) for (int u = 0; u < U; u++) if (g[k][u] > 0) {
      double a = h[k][u], v = r->v[k][u];
      r->v[k][u] = v - te * a;
      if (k == K - 1) continue;
      double dz = te * v * (g[k][u] - a * a / g[k][u]);
      for (int i = 0; i < NK[k]; i++) r->w[k][u][i] -= dz * X[n][C[k][i]];
      r->b[k][u] -= dz;
    }
    r->sesgo -= te;
  }
}
/* solo c varía: 1 - varianza del error / varianza de y */
static double precision_c(const Red *r, int oct, int mask) {
  double g[K][U], h[K][U], se = 0, se2 = 0, sy = 0, sy2 = 0; const double *otro[K];
  for (int k = 0; k < K; k++) estado(2, oct, mask, k, 0, 0, g[k], &otro[k]);
  for (int n = 0; n < 2000; n++) {
    double x[4] = {0, 0, XP[n][2], 0}, y = 0.8 * th(2 * x[2]), e = adelante(r, x, g, otro, h) - y;
    se += e; se2 += e * e; sy += y; sy2 += y * y;
  }
  return 1 - (se2 - se * se / 2000) / (sy2 - sy * sy / 2000);
}
int main(int c, char **a) {
  static const int LARGOS[6] = {250, 500, 1000, 2000, 5000, 20000}, CORTOS[4] = {10, 25, 50, 100};
  int cortos = c == 4, ne = cortos ? 4 : 6; const int *E = cortos ? CORTOS : LARGOS;
  if (c != 3 && c != 4) return 1;
  puts("semilla,pasos,sana,muerta,desde_cero,congelada");
  for (int s = atoi(a[1]); s < atoi(a[2]); s++) {
    preparar(s);
    for (int i = 0; i < ne; i++) {
      Red r; double p[3], z = 0;
      static const int O3[3] = {8, 0, 4};
      for (int j = 0; j < 3; j++) {
        int mask = O3[j] == 8 ? 63 : 63 ^ 4;
        iniciar(s, &r); entrenar_n(&r, 2, O3[j], mask, E[i]); p[j] = precision_c(&r, O3[j], mask);
        if (!j) z = precision_c(&r, 4, 63 ^ 4);
      }
      printf("%d,%d,%.9f,%.9f,%.9f,%.9f\n", s, E[i], p[0], p[1], p[2], z);
    }
  }
  return 0;
}
