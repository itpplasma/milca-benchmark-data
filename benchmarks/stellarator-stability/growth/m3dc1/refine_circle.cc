// refine_circle IN.smb MODEL.txt OUT.smb: split every triangle in four and put boundary nodes on the B-spline edge.
#include <ma.h>
#include <apf.h>
#include <apfMDS.h>
#include <gmi_null.h>
#include <PCU.h>
#include <cmath>
#include <cstdio>
#include <vector>
static std::vector<double> t, cx, cy; static int k;
static void ev(double u, double* x) {
  int n = cx.size(), s = k - 1; while (s < n - 1 && u >= t[s + 1]) s++;
  std::vector<double> a(k), b(k);
  for (int j = 0; j < k; j++) { a[j] = cx[s - k + 1 + j]; b[j] = cy[s - k + 1 + j]; }
  for (int r = 1; r < k; r++) for (int j = k - 1; j >= r; j--) {
    int i = s - k + 1 + j; double w = (u - t[i]) / (t[i + k - r] - t[i]);
    a[j] = (1 - w) * a[j - 1] + w * a[j]; b[j] = (1 - w) * b[j - 1] + w * b[j]; }
  x[0] = a[k - 1]; x[1] = b[k - 1];
}
int main(int c, char** v) {
  MPI_Init(&c, &v); PCU_Comm_Init(); gmi_register_null();
  FILE* f = fopen(v[2], "r"); char line[4096]; for (int i = 0; i < 4; i++) fgets(line, 4096, f);
  int n; fscanf(f, "%d %d", &k, &n); t.resize(n + k); cx.resize(n); cy.resize(n);
  for (double& q : t) fscanf(f, "%lf", &q); for (int i = 0; i < n; i++) fscanf(f, "%lf %lf", &cx[i], &cy[i]); fclose(f);
  apf::Mesh2* m = apf::loadMdsMesh(gmi_load(".null"), v[1]);
  auto report = [&](bool snap) {
    double emax = 0, pmax = 0; int nb = 0; apf::MeshEntity* e; auto* it = m->begin(0);
    while ((e = m->iterate(it))) {
      int d = m->getModelType(m->toModel(e)); if (d == 2) continue; nb++;
      apf::Vector3 p, q; m->getPoint(e, 0, p); m->getParam(e, q);
      double u = atan2(p[1], p[0]) / (2 * M_PI); if (u < 0) u += 1; double x[2];
      for (int i = 0; i < 30; i++) { ev(u, x); double g = remainder(atan2(p[1], p[0]) - atan2(x[1], x[0]), 2 * M_PI); u = fmin(1, fmax(0, u + g / (2 * M_PI))); }
      ev(u, x); emax = fmax(emax, hypot(x[0] - p[0], x[1] - p[1])); if (d == 1) pmax = fmax(pmax, fabs(q[0] - u));
      if (snap && d == 1) { m->setPoint(e, 0, apf::Vector3(x[0], x[1], 0)); m->setParam(e, apf::Vector3(u, 0, 0)); }
    }
    m->end(it); printf("triangles %zu vertices %zu boundary %d, distance to curve %.2e, parameter error %.2e\n", m->count(2), m->count(0), nb, emax, pmax);
  };
  report(false);
  ma::Input* in = ma::makeAdvanced(ma::configureUniformRefine(m, 1)); in->shouldSnap = false; in->shouldTransferParametric = false; in->shouldFixShape = false; ma::adapt(in);
  report(true); report(false); m->verify(); m->writeNative(v[3]);
  m->destroyNative(); apf::destroyMesh(m); PCU_Comm_Free(); MPI_Finalize();
}
