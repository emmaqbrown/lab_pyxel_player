######################
# a few helpful commands
#   - pyxel edit assets.pyxres (run in Terminal to open the editor)
#   - press `esc` to quit game 
######################

import pyxel
import helpers
from player import Player

class Game:
    def __init__(self):
        self.width = 64
        self.height = 64

        pyxel.init(self.width, self.height) 

        pyxel.load("assets.pyxres")  # loads sprites and map
        
        self.player = Player(
            img_bank = 0, 
            editX = 8, 
            editY = 0, 
            width = 8, 
            height = 8,
            scale = 1)
        
        self.tile_map = 0

        self.setup_map_sprites()

        pyxel.run(self.update, self.draw)

    def setup_map_sprites(self):
        '''Sets up Player Sprites based on the location in the map editor'''

        for y in range(pyxel.tilemaps[self.tile_map ].height):
            for x in range(pyxel.tilemaps[self.tile_map ].width):
                tile = helpers.get_tile(x, y)

                if tile == helpers.PLAYER_TILE:
                    self.player.set_pos(x * 8, y * 8)   

                    for yi in range(y, y + (self.player.height // 8)):
                        for xi in range(x, x + (self.player.width // 8)):
                            pyxel.tilemaps[self.tile_map ].pset(xi, yi, helpers.TRANSPARENT_TILE)
 
    def draw(self):
        '''Handles what is drawn on the screen'''

        pyxel.cls(0)    # clears screen
       
        self.draw_play()
    

    def draw_map(self, mapX, mapY):
        """Handles how the map is drawn"""

        pyxel.bltm(
            x= mapX, 
            y = mapY, 
            tm = self.tile_map , 
            u = 0 , 
            v = 0, 
            w = self.width, 
            h = self.height, 
            colkey=helpers.COLKEY)
    
    def draw_play(self):
        '''Handles what is drawn when the game is being played'''

        # draw background color
        pyxel.rect(x=0, y=0, w=self.width, h=self.height, col=helpers.NAVY)
    
        # draw map
        self.draw_map(mapX=0, mapY=0)

        self.player.draw()


    def update(self):
        '''Called every frame of the game'''
  
        self.player.movement()


Game()




