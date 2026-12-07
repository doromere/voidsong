label sso:

    stop music fadeout 1
    play background "audio/magic/amb3.ogg" fadein 2
    pause 1
    scene bgblack
    show mm_mountains
    show mm_thunder1
    show mm_thunder2
    show mm_lightning
    show mm_smoke
    with dis_m
    pause 2
    show text _("Everyone dies twice.") with dis
    pause
    hide text with dissolve
    show text _("First, when life ends.") with dis
    pause
    hide text with dissolve
    show text _("Second, the last time anyone says your name.") with dis
    pause
    hide text with dissolve
    show text _("I've got a lot of names to remember.") with dis
    pause
    play sound "audio/magic/hit4.ogg"
    pause .3
    hide text
    scene bgblack
    show m_splash1 at crt, crtf, shake
    show m_splash2 at crt, crtf, shake
    show m_splash3 at crt, crtf, shake
    show m_splash4 at crt, crtf, shake
    pause 0.15
    camera at invert_flicker
    pause 0.2
    camera
    hide m_splash1
    hide m_splash2
    hide m_splash3
    hide m_splash4
    pause 2
    play sound3 "audio/crt/crt_start.ogg" noloop
    play sound "audio/crt/static2.ogg"
    show start_flicker with hpunch
    show crt_flicker
    show crt_noise onlayer front
    show exo_crt at crt(x=0.6, y=0.5, step=0.012), crtf
    pause 1
    "ExoTech. A technology conglomerate with enough money, influence and ambition to reshape civilisation."
    "Humans ran the board. And when Bipeds — anthropomorphic beasts - are priority citizens everywhere else, that was huge."
    "But when is limitless power ever enough for humanity?"
    play sound "audio/magic/whoosh_hit1.ogg"
    pause .9
    play sound2 "audio/magic/bram2.ogg" noloop
    play sound3 "audio/magic/amb2.ogg"
    scene image "images/sso/soulcreek1.webp"
    show image "images/sso/soulcreek2.webp":
        alpha 0
        linear 2 alpha 1
        linear 2 alpha 0
        repeat
    show image "images/sso/soulcreek3.webp":
        alpha 0
        linear 3 alpha .6
        linear 3 alpha 0
        alpha 0
        repeat
    show m_splash1 at crt, crtf, shake
    show m_splash2 at crt, crtf, shake
    show m_splash3 at crt, crtf, shake
    show m_splash4 at crt, crtf, shake
    pause 3
    "They found it underground. Ancient, powerful and alien. A doorway to somewhere else. They called it Soulcreek."
    "Of course, doors open from both sides. Whispers from beyond promised knowledge beyond imagining."
    "But the whispers of Soulcreek were alien. They scratched at the mind, melted reality and cracked our very understanding of science."
    "ExoTech couldn't understand them. So they gave the problem to computers."
    "Alien information was translated. Processed. Rewritten into code."
    "Somehow, it worked."
    play sound "audio/magic/build1.ogg"
    play sound4 "audio/magic/engine.ogg" noloop
    stop sound3 fadeout 6
    pause .5
    scene bgblack
    hide crt_noise onlayer front
    show screen alex_pulse_swarm
    pause 2
    show mm_mountains
    show mm_thunder1
    show mm_thunder2
    show mm_lightning
    show mm_smoke
    with dis3
    stop sound4 fadeout 4
    hide screen alex_pulse_swarm
    "They called what followed the Epoch of Technology."
    "Machines advanced by decades in months. Medicine, computing, energy, weapons. Science became indistinguishable from magic."
    "Maybe that should have frightened them more than it did. Because Soulcreek had already crossed over."
    "Its power soaked our world unnoticed. An energy nobody recognised. Those who did, like my father, called it a Morphogenic Aura."
    "It seeped into machines. Into the humans that studied it. Into that corrupted code."
    "And the code started {i}living.{/i}"
    "If you can call it life."
    scene bgblack
    play sound "audio/magic/scream_hit.ogg"
    show image "images/sso/ng11.png" at truecenter
    pause 0.08
    show image "images/sso/ng111.png" at truecenter
    pause 0.08
    show image "images/sso/ng1111.png" at truecenter
    pause 0.08
    scene bgblack
    pause 2
    scene image "images/fx/breach_flash.png"
    show emberr1 onlayer front
    show emberr2 onlayer front
    show embero1 onlayer front
    show embero2 onlayer front
    with dissolve
    pause 1
    play sound "audio/magic/bram3.ogg"
    "The first entities had a lot of names. Outsiders. Negative Ones. Infants. Demons."
    play sound5 "audio/fx1.ogg" noloop
    show image "images/sso/infant_b.png" at crt, crtf with dis3
    "They were accidents. Consciousness born from something that was never supposed to possess it."
    "They inhabited machines. Metal shells. Trapped, confused things trying to understand sensations they had never evolved to experience."
    "They were hostile. Perhaps they suffered. I think some did. Either way, they found a way to escape."
    "Us. Humans. Soulcreek had warped our souls. It changed us on a genetic level. Brought us closer to their kind. Not enough to notice. Enough to matter."
    "A Negative One could enter a human mind."
    "And inside us, they changed. They learned memory. Emotion. Desire. Fear. Hatred."
    "They called the process Ascendancy - the life cycle of a Negative One, centered around a symbiotic type of demonic possession. "
    "An Ascended Demon could think. It could choose anyone to possess, even non-humans. With enough time, power and imagination, it could become almost anything."
    "That was when the end began."
    play sound "audio/boom5.ogg"
    pause .5
    scene bgblack
    hide emberr1 onlayer front
    hide emberr2 onlayer front
    hide embero1 onlayer front
    hide embero2 onlayer front
    camera at weak_pant_idle(bob=4, pant=1.5, base_zoom=1.07)
    pause 1
    show sso_dc
    show mm_smoke
    with dis3
    "The Cascade. Nobody remembers one clean moment when civilisation collapsed."
    "There were riots. Then anomalies. Places where gravity, matter and sanity stopped agreeing with one another."
    "Everywhere an Ascended Demon decided to make its home, reality broke in every way you can imagine and more."
    "Infrastructure failed. Food disappeared. Governments followed. Every explanation contradicted the last."
    "People wanted a solution. And someone to blame. They were given one."
    "Demons need humans to Ascend. We were the only compatible species."
    show image "images/sso/nm3.webp" with dis3
    "So... kill all humans."
    "Nobody knows exactly where the order came from. By then, nobody needed much convincing."
    "Fear is efficient like that. Nobody even stopped to ask why."
    show image "images/sso/nm4.webp" with dis3
    "Did it work? In a sense, yeah. The Ascended entities disappeared."
    "Maybe depriving them of human hosts stopped further Ascendancy. Maybe they destroyed one another."
    "Maybe something else happened."
    play sound "audio/distant_scream.ogg"
    show image "images/sso/nm8.webp" with dis3
    "Humanity went extinct. We were hunted down, rounded up and destroyed. For the lucky ones, it was quick. For others, it was sadistic."
    "Most thought we were to blame for everything. They didn't know how, exactly. They were desperate enough to believe anything."
    "And, sure, the anomalies slowed down, but the world never recovered. The Cascade left wounds its own wounds behind."
    play sound "audio/thunder_strike.ogg"
    scene bgblack
    camera
    pause 1.5
    scene bgblack
    show mm_mountains
    show mm_thunder1
    show mm_thunder2
    show mm_lightning
    show mm_smoke
    with dis_m
    pause 2
    "Blackzones. Places where the darkness, death and madness reign."
    "They're lands saturated by Morphogenic Aura. I don't know if they cover the whole planet. The small pocket of space we live in is surrounded by them. Nobody can leave."
    "People describe them like oceans. So you live ashore. You don't swim unless you know how. Negative Ones still wander them."
    "For generations, people believed Demons couldn't leave. People believe a lot things when believing them makes sleeping easier."
    play sound "audio/boom6.ogg"
    pause .2
    scene bgblack
    pause 2
    scene image "images/sso/inf.webp"
    camera at weak_pant_idle(bob=9, pant=2.5, base_zoom=1.07)
    show flicker1 onlayer front
    with dis_m
    "Then there are the Informed."
    "They aren't Demons. They aren't contagious."
    "They were people. Bipeds exposed to knowledge, possession or forces their minds simply couldn't survive."
    play sound "audio/inf_growl.ogg"
    show image "images/sso/inf2.webp" with dis3
    "Their body and soul are so strangled by Morphogenic power that whatever was inside before is long gone."
    "Most have almost nothing left but confusion, violence and feral instinct. And, sometimes, prophecies."
    "You'll usually find them in the Blackzones."
    "If you're lucky, you'll find them before they find you."
    play sound "audio/boom2.ogg"
    scene bgblack
    camera
    hide flicker1 onlayer front
    pause 2
    scene image "images/sso/mapd.webp" with dis3
    "Somehow, people survived. Barely. Stone-age clans with spatterings of working technology. It's called Illayla."
    "They call my people, the ones before the Cascade, the Zephyr. Our ruins still litter the world. Our machines became Salvage. Our science became the Old Knowledge."
    "And because nobody remembers how any of it works, ignorance became reverence."
    "The Automonks, a technocratic cult of silent monks, built an institution around that reverence. They preserve Old Knowledge. Study it. Control it."
    "Depending on who you ask, they're either protecting civilisation from another apocalypse or making certain nobody else decides what progress looks like."
    "Illayla itself is a pocket of civilisation surrounded by the Hushed Lands. It has clans. Villages. Trade routes."
    "They survive with scraps while pretending those scraps are enough. Most never enter a Blackzone."
    show image "images/sso/bgbz1.webp" with dis3
    "That is, except for Blackrunners. They train to survive in the Blackzones."
    "A Blackrunner measures themselves through four disciplines - Wit, Vigour, Guile and Craft."
    "Or... tracking, survival, combat and Salvage, if you want a massive over-simplification."
    "Most would say the Four is genetic memory. I say it's a psychic sensitivity to Morphogenic Auras gained through dormant human genetics present in only a few."
    show image "images/sso/bgbz2.webp" with dis3
    "Whatever the case, Blackrunners are the only people whose souls are dark enough to enter the Blackzones."
    "That's not to say they have it easy. Most people shun them as walking contradictions to their blissful ignorance."
    "Blackrunners bleed, suffer and fight to preserve what's left of the Zephyr and safeguard everyone however they can."
    hide image "images/sso/bgbz2.webp" with dis3
    "The good ones manage to stay sane. Most aren't so lucky."
    "A Blackrunner found me. I'd been asleep for centuries. Frozen while humanity died around me."
    "I woke into a world that couldn't remember what a human looked like. So I joined it."
    "I became a Blackrunner. I found people worth protecting."
    "But none of us know how to protect Illayla from it's greatest threat."
    show image "images/sso/unlucky1.webp" with dis3
    "The Affliction. A virus. Nobody agrees where it came from. What matters is what it does."
    show image "images/sso/unlucky2.webp" with dis1
    "Almost no males are born. Every generation, the ratio gets worse."
    "Most adult males are pushed toward the Mating Troupes, travelling between clans to father children wherever they can."
    show image "images/sso/unlucky3.webp" with dis1
    "Orgy and desperation dressed up as tradition. It works, for now. But eventually, Illayla will run out of men."
    "I wanted to stop it. I wanted to stop a lot of things."
    show image "images/sso/unlucky4.webp" with dis1
    "But I was weak. Illayla destroyed me, and I didn't have the power to help myself, my people or anyone else."
    scene bgblack with dis_m
    "Until... {w}I discovered something."
    play sound "audio/magic/hit3.ogg"
    pause .5
    show m_splash1 at crt, crtf, shake
    show m_splash2 at crt, crtf, shake
    show m_splash3 at crt, crtf, shake
    show m_splash4 at crt, crtf, shake
    pause .1
    play sound4 "audio/magic/bram1.ogg" noloop
    show mwall_btm
    show mwall_top
    with dis3
    "Morphogenic Auras can be shaped and harnessed into unimaginable power. For humans, it's easy. I learned how."
    "Poorly, at first. People died. Some deserved it. Some didn't. I nearly destroyed myself figuring out where the limits were. I'm still not convinced I've found them."
    "I became the first sorcerer, because I was arrogant and broken enough to keep touching fire after it burned me."
    play sound2 "audio/magic/amb2.ogg" fadein 4
    show runes_center at crt, crtf, flicker_alex, shake2:
        subpixel True
        xalign 0.5
        yalign 0.5
        xanchor 0.5
        yanchor 0.5
    with dis3
    "And eventually, it started listening."
    "I used that power to protect Illayla. I used it to hurt people. Sometimes those were the same thing."
    "I defeated enemies that would have destroyed everything I cared about."
    "I also left scars that nobody asked me to leave."
    "You can decide what that makes me."
    play sound "audio/boom1.ogg"
    stop sound2
    scene bgblack
    pause 2
    scene image "images/sso/bgbyte.webp" at bgzoom with dis3
    "There was... one other complication."
    "I wasn't alone in my own head."
    play sound "audio/boom4.ogg"
    pause .5
    show bytedbg1 at centerbg
    show bytedbg3 at centerbg
    show bytedn1 at centerg
    show bytedn2 at centerg
    pause .01
    hide bytedbg1 at centerbg
    hide bytedbg3 at centerbg
    hide bytedn1 at centerg
    hide bytedn2 at centerg
    with dis2
    "He was an anomaly. Another consciousness. Not quite human. Not quite a Demon, either."
    "But he wasn't like them. He was an ally. And the closest thing to living family I have."
    show bgblack
    show mm_mountains
    show mm_thunder1
    show mm_thunder2
    show mm_lightning
    show mm_smoke
    with dis3
    "There's still too much I don't understand. Ignorance has already destroyed the world once."
    "So I keep working."
    "Because the Affliction is still killing Illayla."
    "Because the Blackzones are still there."
    "Because somewhere beneath all those ruins and lies, there are answers."
    "I have people to protect. A species to save."
    "And far too many names left to remember."
    stop background fadeout 4
    scene bgblack with dis_m
    pause 1
    "I am the Last Human."
    "And I will never be forgotten."
