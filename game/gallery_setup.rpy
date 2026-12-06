#a very simple gallery
init python:

    maxnumx = 3
    maxnumy = 3
    maxthumbx = config.screen_width / (maxnumx + 1)
    maxthumby = config.screen_height / (maxnumy + 1)
    maxperpage = maxnumx * maxnumy
    gallery_page = 0
    closeup_page = 0


    class GalleryItem:
        def __init__(self, name, images, thumb, locked="lockedthumb"):
            self.name = name
            self.images = images
            self.thumb = thumb
            self.locked = locked
            self.refresh_lock()

        def num_images(self):
            return len(self.images)

        def refresh_lock(self):
            self.num_unlocked = 0
            lockme = False
            for img in self.images:
                if not renpy.seen_image(img):
                    lockme = True
                else:
                    self.num_unlocked += 1
            self.is_locked = lockme

    gallery_items = []
    gallery_items.append(GalleryItem("{color=#ffffff}{/color}", ["img1"], "thumb1"))

#gallery background
image gray = "images/gallery/gbackground.webp"

#gallery locked image
image lockedthumb = ("images/gallery/thumbs/locked.png")

#gallery images
image img1 = ("images/cgs/stranger_death.png")

#gallery thumbnails images
image thumb1 = ("images/gallery/thumbs/stranger.png")
