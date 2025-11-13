"""Module principal : génération et analyse de suites de Syracuse."""

# imports
from plotly.graph_objects import Scatter, Figure


### NE PAS MODIFIER ###
def syr_plot(lsyr):
    """Trace la suite de Syracuse à l’aide de Plotly."""
    title = "Syracuse" + " (n = " + str(lsyr[0]) + " )"
    fig = Figure({
        'layout': {
            'title': {'text': title},
            'xaxis': {'title': {'text': "x"}},
            'yaxis': {'title': {'text': "y"}},
        }
    })

    x = list(range(len(lsyr)))
    t = Scatter(x=x, y=lsyr, mode="lines+markers", marker_color="blue")
    fig.add_trace(t)
    fig.show()
#######################


def syracuse_l(n):
    """Retourne la suite de Syracuse de source n."""
    l = []
    nombre=n
    l.append(nombre)
    while nombre != 1:
        if nombre % 2 == 0:
            nombre = nombre // 2
        else:
            nombre = 3 * nombre + 1
        l.append(nombre)
    return l


def temps_de_vol(l):
    """Retourne le temps de vol d'une suite de Syracuse."""
    return len(l) - 1


def temps_de_vol_en_altitude(l):
    """Retourne le temps de vol en altitude d'une suite de Syracuse."""
    premier_terme=l[0]
    for i in range (len(l)-1):
        if l[i+1]<premier_terme:
            n=i
            break
    return n



def altitude_maximale(l):
    """Retourne l'altitude maximale d'une suite de Syracuse."""
    return max(l)


def main():
    """Fonction principale : test des fonctions secondaires et affichage du graphique."""
    lsyr = syracuse_l(15)
    syr_plot(lsyr)
    print("Temps de vol :", temps_de_vol(lsyr))
    print("Temps de vol en altitude :", temps_de_vol_en_altitude(lsyr))
    print("Altitude maximale :", altitude_maximale(lsyr))


if __name__ == "__main__":
    main()
