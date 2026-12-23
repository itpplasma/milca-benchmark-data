// tri2smb IN.tri OUT.smb: mesh of ring_mesh.py with its geometric classification.
#include <apf.h>
#include <apfMDS.h>
#include <apfMesh2.h>
#include <gmi_null.h>
#include <gmi.h>
#include <PCU.h>
#include <cstdio>
#include <vector>
int main(int c, char** v) {
  MPI_Init(&c, &v); PCU_Comm_Init(); gmi_register_null();
  FILE* f = fopen(v[1], "r"); int nv, ne, nt; if (fscanf(f, "%d %d %d", &nv, &ne, &nt) != 3) return 1;
  apf::Mesh2* m = apf::makeEmptyMdsMesh(gmi_load(".null"), 2, false);
  std::vector<apf::MeshEntity*> p(nv);
  for (int i = 0; i < nv; i++) { double x, y, u; int d, t; if (fscanf(f, "%lf %lf %d %d %lf", &x, &y, &d, &t, &u) != 5) return 1;
    p[i] = m->createVertex(m->findModelEntity(d, t), apf::Vector3(x, y, 0), apf::Vector3(u, 0, 0)); }
  for (int i = 0; i < ne; i++) { int a, b, t; if (fscanf(f, "%d %d %d", &a, &b, &t) != 3) return 1;
    apf::MeshEntity* e[2] = {p[a], p[b]}; m->createEntity(apf::Mesh::EDGE, m->findModelEntity(1, t), e); }
  for (int i = 0; i < nt; i++) { int a[3], t; if (fscanf(f, "%d %d %d %d", a, a + 1, a + 2, &t) != 4) return 1;
    apf::ModelEntity* g = m->findModelEntity(2, t); apf::MeshEntity* q[3] = {p[a[0]], p[a[1]], p[a[2]]}, *e[3];
    for (int k = 0; k < 3; k++) { apf::MeshEntity* w[2] = {q[k], q[(k + 1) % 3]}; e[k] = apf::findUpward(m, apf::Mesh::EDGE, w); if (!e[k]) e[k] = m->createEntity(apf::Mesh::EDGE, g, w); }
    m->createEntity(apf::Mesh::TRIANGLE, g, e); }
  fclose(f); m->acceptChanges(); m->writeNative(v[2]); printf("written %zu triangles\n", m->count(2));
  m->destroyNative(); apf::destroyMesh(m); PCU_Comm_Free(); MPI_Finalize();
}
