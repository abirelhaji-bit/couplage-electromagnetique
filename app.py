
        if self.bas < self.haut:
            milieu = (self.bas+self.haut)/2
            self.f.set_val(round(milieu,2) if self.bas < round(milieu,2) < self.haut else milieu)
        else:
            self.actualiser()

    def vue(self,titre):
        self.page = titre
        self.actualiser()

    def exporter(self,event):
        nom = f'{self.g}_{self.page}_{self.freq:.3f}GHz_q{self.ratio:.2f}.png'
        self.info.set_text('')
        try:
            self.fig.savefig(nom,dpi=160)
            self.info.set_text('Image enregistrée dans\nle dossier de travail.')
        except OSError:
            self.info.set_text('Écriture impossible dans ce dossier.')
        self.fig.canvas.draw_idle()

    def gif(self,event):
        """Exporter une période de E à vitesse ralentie."""
        from matplotlib.animation import PillowWriter
        if self.anime:
            self.animation(None)
        self.vue('Champs')
        if not self.valide:
            return
        nom = f'{self.g}_{self.freq:.3f}GHz_q{self.ratio:.2f}.gif'
        writer = PillowWriter(fps=12)
        try:
            with writer.saving(self.fig,nom,dpi=80):
                for _ in range(32):
                    self.avancer()
                    writer.grab_frame()
            self.info.set_text('GIF enregistré dans le dossier\nde travail.')
        except OSError:
            self.info.set_text('Écriture impossible dans ce dossier.')
        self.fig.canvas.draw_idle()

    def animation(self,event):
        if not self.anime:
            self.vue('Champs')
            if not self.valide:
