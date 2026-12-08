import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo
    import numpy as np
    import matplotlib.pyplot as plt
    import json

    return json, np, plt


@app.cell
def _():
    save_path = '_output_/'
    return (save_path,)


@app.cell
def _():
    ## Particle 1
    p1_chem = 'Al2O3'
    p1_radi = 1

    ## Particle 2
    p2_chem = 'ZnO'
    p2_radi = 1

    p2_fr_v = 0.318375310393756

    ## Box size
    X_len = 500
    Y_len = 500
    Z_len = 0

    ## Calculation params
    iter_lim = 1e6
    return (
        X_len,
        Y_len,
        Z_len,
        iter_lim,
        p1_chem,
        p1_radi,
        p2_chem,
        p2_fr_v,
        p2_radi,
    )


@app.cell
def _(
    X_len,
    Y_len,
    Z_len,
    iter_lim,
    json,
    np,
    p1_chem,
    p1_radi,
    p2_chem,
    p2_fr_v,
    p2_radi,
    plt,
    save,
    save_path,
):
    particles = []
    p1_count, p2_count = 0, 0
    p1_volum, p2_volum = 0, 0
    first_p = True

    running = True
    while running:

      #Generate a new particle
      if first_p:
        pn_type  = 1
        pn_chem = p1_chem
        pn_radi = p1_radi
      elif p2_volum/(p1_volum+p2_volum) < p2_fr_v:
        pn_type  = 2
        pn_chem = p2_chem
        pn_radi = p2_radi
      else:
        pn_type  = 1
        pn_chem = p1_chem
        pn_radi = p1_radi

      #Allocate the new particle
      iter = 0
      acc = False
      while iter < iter_lim and acc == False:
        pn_co_x = np.random.uniform(0, X_len)
        pn_co_y = np.random.uniform(0, Y_len)
        pn_co_z = np.random.uniform(0, Z_len)

        if first_p:
          first_p = False
          acc = True
        else:
          acc = True
          for p in particles:
            sq_dist = (pn_co_x-p['X'])**2 + (pn_co_y-p['Y'])**2 + (pn_co_z-p['Z'])
            if sq_dist < (pn_radi+p['r'])**2:
              acc = False
              pass
        iter +=1

      if acc:
        particle = {'chem': pn_chem,
                    'X'   : pn_co_x,
                    'Y'   : pn_co_y,
                    'Z'   : pn_co_z,
                    'r'   : pn_radi}
        particles.append(particle)
        if pn_type == 1:
          p1_count +=1
          p1_volum += 4/3*np.pi*(pn_radi**3)
        elif pn_type == 2:
          p2_count +=1
          p2_volum += 4/3*np.pi*(pn_radi**3)
        print("\rCurrently {} particles".format(len(particles)), end="")
      else:
        break
    print("\n")

    if save:
      file_name = "{}__Box{}x{}x{}__{}_{:.2f}v{}__{:.2f}PSR__{}Pts".format(
          n_calc, X_len, Y_len, Z_len, p1_chem, 100*p2_volum/(p1_volum+p2_volum), p2_chem, p1_radi/p2_radi, len(particles))
      with open (save_path+file_name+'.json' , 'w') as file:
        json.dump(list(particles) , file)
      print("Saved at {}.json \n".format(save_path+file_name))
      n_calc +=1

    print("Lattice generated with {} particles \n".format(len(particles)))

    if Z_len == 0:
      fig = plt.figure(figsize=(2,2), dpi=300, facecolor='w', constrained_layout=0)
      ax = fig.add_axes([0,0,1,1])

      for particle in particles:
        if particle['chem'] == 'Al2O3':
          p_color = 'b'
        elif particle['chem'] == 'MgO':
          p_color = 'r'
        elif particle['chem'] == "ZnO":
          p_color = 'g'
        circle = plt.Circle((particle['X'],particle['Y']), particle['r'],
                            color=p_color, lw=0)
        ax.add_artist(circle)

      ax.set_aspect(1)
      ax.set_xlim(0, X_len)
      ax.set_ylim(0, Y_len)

      ax.set_title("{} particles in total".format(len(particles)),
                  size='small')

      if save:
        fig.savefig(save_path+file_name+'.pdf', bbox_inches='tight' , dpi=400 , transparent=True)

      plt.show()
    return (n_calc,)


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
