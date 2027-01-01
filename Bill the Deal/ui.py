def about(bg_color='pink'):
    img = mpl.imread.Toplevel()("./images/about.png")
    fig, ax = mpl.subplots()
    rect = mplp.Rectangle((0, 0), 1, 1, linewidth=1, edgecolor='none', facecolor=bg_color)
    ax.add_patch(rect)
    ax.imshow(img)
    ax.axis('off')

    #tk.Toplevel()
    img.grab_set()
    #mpl.imshow(img)
    #mpl.axis('off')

    mpl.show()
    pass