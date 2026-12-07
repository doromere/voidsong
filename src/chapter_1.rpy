label ch_1:

    stop music fadeout 1
    pause .8
    play sound2 "audio/blast.ogg" noloop
    pause .7
    play sound "audio/intro/intro_blast.ogg"
    play sound3 "audio/intro/intro_fire.ogg"
    play sound4 "audio/intro/intro_fire2.ogg"
    play sound5 "audio/intro/intro_screams.ogg" fadein 3
    play sound6 "audio/intro/intro_screams2.ogg" fadein 1
    scene bgintro1
    show intro_fire
    show firem onlayer front
    show fire onlayer front
    show fire_small
    show intro_blast
    with hpunch
    show emberr1 onlayer front
    show emberr2 onlayer front
    show embero1 onlayer front
    show embero2 onlayer front
    pause 3
    ash "We're under attack!"
    sy "{size=50}To the fences! {b}Now!{/b} Call back the patrols! Get them into-{/size}" with hpunch
    window hide
    play sound "audio/blast2.ogg"
    play sound7 "audio/intro/intro_screams3.ogg" noloop
    show intro_blast with hpunch
    pause 2
    window auto
    ash "Lord Sylas, the Sugar stacks are burning!"
    sy "{size=17}It's {b}him{/b}...{/size}"
    sy "{size=50}{b}You! Get those fires out! I want-{/b}{/size}" with hpunch
    play sound "audio/intro/mylo_shot_intro.ogg"
    pause .2
    play sound8 "audio/intro/intro_screams4.ogg" noloop
    play sound7 "audio/blood_splatter.ogg" noloop
    show image "images/fx/blood_splatter.png":
        alpha 1
        linear 3 alpha 0
    with hpunch
    sy "{size=17}Ngh... son of a-... {/size}{b}find him!{/b} {b}{i}Now!{/i}{/b}"
    ash "He's in the camp! By the-"
    window hide
    play sound "audio/blast3.ogg"
    play sound7 "audio/intro/intro_screams3.ogg" noloop
    play sound8 "audio/intro/intro_screams5.ogg"
    show intro_blast with hpunch
    pause 2
    window auto
    sy "Get back here, you cowards! He's {b}one{/b} man! Where's your courage?!" with hpunch
    stop sound8 fadeout 3
    sy "{size=50}{b}Show yourself, boy!{/b}{/size}" with hpunch
    window hide
    play sound "audio/intro/mylo_multishot_intro.ogg"
    show image "images/fx/mylo_dark2.png":
        ypos 1.5
    pause 3
    play sound "audio/mylo_shot4.ogg"
    pause 0.15
    show image "images/fx/mylo_dark2.png":
        ypos 0
    with moveff
    pause 0.20
    play sound7 "audio/intro/intro_blast2.ogg" noloop
    play sound8 "audio/intro/intro_trans.ogg" noloop
    scene bgblack
    stop sound3
    stop sound4
    stop sound5
    stop sound6
    hide emberr1 onlayer front
    hide emberr2 onlayer front
    hide embero1 onlayer front
    hide embero2 onlayer front
    hide firem onlayer front
    hide fire onlayer front
    with hpunch
    window auto
    pause 3.8
    play sound5 "audio/blast2.ogg" noloop
    play background "audio/intro/intro_fire4.ogg"
    scene bgintro2
    show intro_mist
    camera at run_bob(bob_speed=0.4, sway_speed=0.50, bob=26, sway=10, tilt=1.0)
    show expression "images/fx/pain.webp" as pain1 onlayer front:
        alpha .3
        linear .5 alpha .1
        linear .5 alpha .3
        repeat
    show expression "images/fx/sylas_blood1.png" as blood11 onlayer front
    show expression "images/fx/sylas_blood2.png" as blood22 onlayer front:
        alpha .6
        linear .6 alpha .3
        linear .6 alpha .6
        repeat
    play sound2 "audio/intro/intro_panting.ogg"
    play sound3 "audio/intro/intro_bushes.ogg"
    play sound4 "audio/heartbeat_fast.ogg"
    pause 2
    play sound "audio/intro/intro_rise.ogg"
    pause 2.85
    stop sound2
    stop sound3
    hide blood11 onlayer front
    hide blood22 onlayer front
    hide pain1 onlayer front
    stop sound4
    play background "audio/night_atmos.ogg"
    scene bgblack
    pause 3
    scene bgintro2
    play sound2 "audio/intro/intro_panting2.ogg" fadein 1
    play sound3 "audio/heartbeat1.ogg" fadein 1
    show bgintro2
    show intro_mist
    camera at threat_scan(base_zoom=2.2)
    show expression "images/fx/sylas_blood1.png" as blood1 onlayer front:
        alpha .5
    show expression "images/fx/sylas_blood2.png" as blood2 onlayer front:
        alpha .2
        linear .6 alpha .1
        linear .6 alpha .2
        repeat
    show expression "images/fx/pain.webp" as pain onlayer front:
        alpha .3
        linear .5 alpha .1
        linear .5 alpha .3
        repeat
    pause 6
    show image "images/fx/mylo_dark.png":
        ypos 1.5
    sy "{size=17}Ngh... wh-... {/size}{size=45}{b}Where are you?!{/b}{/size}"
    window hide
    pause 2
    window auto
    sy "{size=17}Always playing with your food...{/size}"
    sy "This predator game grows old! I've been hunted by worse than you!"
    window hide
    pause 2
    window auto
    sy "{b}Show yourself, cat!{/b}"
    window hide
    pause 2
    show image "images/fx/mylo_dark.png":
        ypos 0
    with moveff
    pause 0.16
    play sound8 "audio/mylo_shot5.ogg" noloop
    play sound7 "audio/intro/intro_blast2.ogg" noloop
    hide blood1 onlayer front
    hide blood2 onlayer front
    hide pain onlayer front
    stop sound2
    stop sound3
    scene bgblack
    camera
    play sound "audio/intro/sylas_scream2.ogg"
    pause 2
    camera at weak_pant_idle(bob=9, pant=2.5, base_zoom=1.07)
    scene bgintro2
    show intro_mist onlayer front
    with dis_m
    window auto
    pause 1
    sy "Y- you... you {b}son of a-{/b}"
    show mylo angry at centerm1 with dis
    m "Any more whining comes tumbling out your cunt mouth, and I blow your last thoughts out the back of your skull."
    show mylo scowl at centerm2 with dis
    sy "{size=17}G-... gods... gods damnit...{/size}"
    show mylo nm with dis
    m "Honestly, I thought you'd be harder to find. Final words?"
    show mylo n with dis
    sy "{b}Fuck you!{/b}" with hpunch
    show mylo smirk at jolt
    m "Oooh. Poor choice."
    show mylo n with dis
    sy "You think you're {i}changing{/i} anything?! You'll be rotting in a cell by dawn!"
    show mylo roll at jolt
    m "If I were you I'd be more worried about the next few minutes, which I'm planning to make quite difficult for you."
    show mylo scowl with dis
    sy "Even if-... ngh... is this little show supposed to intimidate me? You'd never-"
    show mylo angry with dis
    m "And still he whines. You're like an advert for natural selection."
    sy "You should've {b}talked{/b} to me! I never acted against you! Not when you burned the Harrow down! Not when you-"
    play audio "audio/mylo_shot4.ogg"
    pause 0.35
    hide mylo with dis
    show expression "images/fx/pain.webp" as pain onlayer front:
        linear .2 alpha .6
        linear 2 alpha 0
    sy "{size=50}{b}Arrrghhh!{/b}{/size}" with hpunch
    m "Talk, or I fuck the hole."
    sy "{size=17}D-... don't... p-...{/size}"
    show mylo scowl at centerm1 with dis
    m "Go on. Beg. Make my day."
    show mylo scowl at jolt
    m "You know what I want. Spill it. I've got more bullets."
    show mylo scowl with dis
    sy "Gah! Ngh... you-... you'll..."
    show mylo angry with dis
    m "Where is he, Sylas?"
    show mylo scowl with dis
    sy "You'd never find him!"
    show mylo roll with dis
    m "I found {i}you{/i} easy enough."
    show mylo scowl with dis
    sy "You have-... no idea what you're digging into!"
    show mylo angry with dis
    m "Where's his hideout?"
    show mylo scowl with dis
    sy "You're-... you're a dead man walking..."
    show mylo scowl at jolt
    m "{b}Where?{/b}"
    sy "Wh-... what do you want with {i}him?{/i} Why are you doing this?!"
    sy "I{w=.5}.{w=.5}.{w=.5}.{w=1} {b}I don't know anything, okay?!{/b} I never- ngh... I never saw him! Nobody does! A scout brings the orders!"
    show mylo angry with dis
    m "Who's the scout?"
    show mylo scowl with dis
    sy "It's different every time! I never even saw the last one!"
    show mylo scowl at jolt
    m "I want a name."
    sy "I don't know it!"
    show mylo angry at jolt
    m "The {b}{i}name.{/i}{/b}"
    show mylo scowl with dis
    sy "Even if I knew it-... better you kill me than {i}him.{/i}"
    show mylo roll at jolt
    m "Hm."
    show mylo angry with dis
    m "You're not much good to me alive, are you?"
    hide mylo with moveoutright
    "..."
    sy "{size=18}You shouldn't have come here tonight...{/size}"
    sy "They know where you are! You're done for!"
    show image "images/fx/mylo_dark.png":
        zoom 1.5
        xpos .5
    sy "{size=45}{b}You hear me, Mylo?! You're done!{/b}{/size}" with hpunch
    play audio "audio/mylo_shot4.ogg"
    show image "images/fx/mylo_dark.png"
    show image "images/fx/mylo_dark.png":
        zoom 1.5
        xpos -.2
    with moveff
    pause 0.35
    stop background2
    play sound5 "audio/blast2.ogg" noloop
    scene bgwhite2
    hide intro_mist onlayer front
    camera
    show bgwhite:
        alpha 1
        pause 2
        linear 3 alpha 0
    show dust1:
        alpha .3
    show dust2:
        alpha .3
    play background "audio/creep_amb.ogg"
    play sound "audio/intro_creep.ogg"
    window hide
    pause 1
    window auto
    show image "images/fx/intro_title2.png":
        parallel:
            subpixel True
            xalign 0.5
            yalign 0.5
            xanchor 0.5
            yanchor 0.5
            linear 10 zoom 1.2
        parallel:
            alpha 0
            linear 2 alpha 1
            pause 1
            linear 8 alpha 0
    pause 1
    show image "images/fx/intro_title.png":
        parallel:
            subpixel True
            xalign 0.5
            yalign 0.5
            xanchor 0.5
            yanchor 0.5
            linear 10 zoom 1.2
        parallel:
            alpha 0
            linear 4 alpha 1
            pause 1
            linear 4 alpha 0
    pause 14
    $ mc = renpy.input(_("Enter the Last Human's name or blank confirm for the default name, {b}Alex{/b}."), length=15)
    $ mc = mc.strip()
    if mc == "":
        $ mc = _("Alex")
    pause 1

    menu:
        "New story.":
            jump chs_1

    label chs_1:
    play sound "audio/intro/intro_blast2.ogg" noloop
    play background "audio/dungeon_atmos.ogg" fadein 3
    scene bgblack
    pause 3.5
    "Jail. Population: me."
    "After listening to chieftains and their bullshit for fifteen years, it'd be a relief to meet one that just wants to stab me in the face."
    scene bgdungeon with dis_m
    pause 1
    "Might've avoided capture if I'd been faster."
    "All for nothing. Sylas didn't know a thing. If it'd saved his life, he would've sung to me. He would've shit on his lunch and licked the plate."
    "A whole season tracking down that syphilitic cockroach. I killed a lot of people for it. Tortured a few more. All to end up here."
    play sound "audio/jail_door.ogg"
    "Gods, she took her time."
    m "Didn't think your execution plan involved boring me to death."
    "I lift my head up. I'm sore all over, arms splayed at my sides and wrists bound to the wall behind me."
    "I squint. The dim light makes it hard to see, but you could piss up my nostrils and I'd still recognise her scent."
    show dre scowl at centerd1 with dissolve
    pause 1
    m "Don't you {i}ever{/i} change your clothes...?"
    show dre angry with dis
    d "You disappoint me."
    show dre scowl with dis
    m "It's hard for me to say sorry with a straight face."
    show dre angry with dis
    d "I'm not here for your jokes."
    show dre scowl with dis
    d "Five years. You've been slaughtering Ashlander gangs for {b}five years{/b}. Never mind the fallout. Never mind the bystanders. So many dead."
    m "Did I make the ickle-wickle murder-wurder gangs feel sad?"
    show dre snarl at jolt
    d "They're {b}people.{/b} Some are lost, yes, but there are innocents among them."
    show dre scowl with dis
    d "I've seen the fires you left behind. I've seen the bodies. Spoken with the survivors."
    show dre snarl at jolt
    d "How many lives have you taken on your little crusade?"
    show dre scowl with dis
    m "Would I score points for children?"
    show dre flinch at jolt
    d "I suggest you take this seriously. We've never had a rogue Blackrunner quite like you. There are enough skeletons in your wake to fill our cemetery twice over."
    show dre scowl with dis
    m "So build {i}three.{/i}"
    show dre snarl at jolt
    d "You've betrayed your clan. You've betrayed the Blackrunners who took you in. You're pathetic. Heartless. Tiny. Cruel."
    m "I object to 'tiny'."
    show dre sad with dis
    d "I've been chasing you for {b}so{/b} long. You've carved the Blackzones apart with needless malice."
    show dre snarl at jolt
    d "So many clans gone. The White Claws. The Duskborn. And now the Crows."
    m "It's like you {i}want{/i} to jerk off my ego."
    show dre snarl at centerd2 with dis
    "She snarls and edges closer."
    show dre scowl at jolt
    d "I {b}had{/b} to stop you."
    m "Took your time. How'd you find me?"
    show dre angry with dis
    d "Curious cats leave evidence. And Sylas {i}knew{/i} you were coming."
    show dre scowl with dis
    m "Ugh. He tipped you off, did he? Dull."
    show dre snarl at jolt
    d "He didn't know anything. You knew that."
    m "What, you miss him? The guy that used {i}kids{/i} as {i}shields?{/i}"
    show dre angry with dis
    d "Don't act like you're above that."
    m "Gods, no. I'm not an actual kid killer. I usually just gnaw on the bones."
    show dre scowl with dis
    d "Sylas was the bait. You're the prize, and you're far more dangerous than he ever was."
    m "So, you sit back, let me do the shooting, then swoop in and grab me after."
    show dre smirk with dis
    d "Two birds, one stone."
    show dre angry with dis
    d "But you got careless. You let your whole act get sloppy."
    show dre scowl with dis
    m "Nothing wrong with a nice sloppy hole. And for what it's worth, children make really bad shields."
    show dre sad with dis
    d "Everything's a joke to you."
    show dre sad at jolt
    d "If I release you, you'll carry on killing. Smoke and flame. That's all you leave behind. On and on it'll go."
    show dre scowl at centerd3 with dis
    d "And I {i}know{/i} why you wanted Sylas. I know who you're looking for."
    show dre angry with dis
    d "You'll never get to him, Mylo."
    show dre sad with dis
    d "And if you did? There'd be nothing left of you."
    m "It's cute. You, trying to stop me."
    show dre snarl at jolt
    d "He isn't someone you want knowing your name."
    show dre scowl with dis
    m "You're protecting him."
    show dre snarl at jolt
    d "I'm protecting {b}you!{/b}"
    show dre flinch with dis
    d "There are easier paths to death."
    show dre scowl with dis
    m "Not for a pussy."
    show dre sad with dis
    d "...Mylo."
    show dre sad at jolt
    d "You're a Draconi."
    show dre nm with dis
    d "You're a Blackrunner."
    show dre flinch with dis
    d "And you're {b}not{/b} the monster you're pretending to be."
    show dre sad with dis
    d "Come back to us."
    m "Why? I hate your clan. I hate your people. I hate this {i}place.{/i} You treated me like a dogshit on the end of a stick."
    show dre scowl with dis
    m "You only ever give a damn about people if they're an asset or a problem."
    m "And you will never be able to afford me."
    show dre sad with dis
    d "...Very well."
    show dre scowl at jolt
    "Any trace of sympathy she might've somehow fooled herself into believing she was capable of fades away."
    show dre angry with dis
    d "As chieftain of the Draconi, your clan of birth, I decree that your violence has no place in this world. I disown you as a member of our clan."
    show dre sad with dis
    d "In light of the destruction you've wrought on the people of this land, I see no path where your freedom leads to anything but more chaos."
    show dre scowl at jolt
    d "So I sentence you to death."
    "..."
    m "Awesome."
    show dre angry with dis
    d "{size=18}Mylo... {w}this is the part where you beg for your life.{/size}"
    m ".{w=.2}.{w=.2}.{w=1}Would it help?"
    show dre smirk with dis
    "I know that look. She's {i}plotting{/i}."
    show dre smirk at jolt
    d "I might have another use for you. A little mystery I need solving. I hear you like those."
    m "At least tongue my hole before making me your bitch."
    show dre nm with dis
    d "Call it whatever you like. But you'll hear me out."
    show dre n with dis
    m "I was perfectly happy out there rubbing my junk on everything."
    show dre smirk with dis
    d "Oh, I've heard. Slaughtering Ashlanders to get closer to the most dangerous man alive? That's quite the mission."
    show dre n with dis
    m "It's not like anyone will miss a few Ashlanders. I probably saved more lives than I ended."
    show dre angry at jolt
    d "You're anything but an altruist. You're a scared little person seeking death."
    m "Still not {i}that{/i} little."
    show dre nm with dis
    d "The only solution I see is to give you a job that'll keep you far away from here. Where you'll be safe."
    show dre n with dis
    m "Do you actually think you {i}care{/i} about me?"
    show dre flinch at jolt
    d "Then it'll keep everyone else safe from {i}you.{/i}"
    show dre n with dis
    m "I'm not interested."
    show dre angry with dis
    d "You don't care for your life, is that it?"
    show dre scowl with dis
    m "That's {i}it{/i}."
    show dre smirk at jolt
    d "Then I'll execute you right now."
    show dre nm with dis
    d "I have the blade. Right here. It won't hurt."
    show dre n with dis
    d "Just one swing. Lights out. Say the word."
    "..."
    show dre sad with dis
    d "It's easy to imagine the blissful embrace of nothingness will grant you peace."
    show dre nm with dis
    d "But I know you believe any future is better than none at all."
    show dre n at jolt
    d "I believe that too."
    m "...Pfft. {w}What's the job?"
    show dre smirk with dis
    "She gives me the {i}look{/i}. Smug and satisfied, her mouth twisted like a tarantula's ringpiece."
    show dre nm with dis
    d "I need you to find someone for me."
    show dre n with dis
    m "Someone higher on your shit list than me? I need to learn their secrets."
    show dre smirk with dis
    d "Someone a bit closer to your calibre."
    "..."
    m "{b}Pah!{/b} Haha! {b}{i}Him?!{/i}{/b} That's a joke, yeah? You're trying to make me die happy?" with hpunch
    show dre scowl with dis
    d "I've never been more serious."
    m "You're {i}aggressively{/i} naïve. If you told me your god was a yeast infection, I'd believe you."
    show dre angry with dis
    d "Don't play games with me. You were his acolyte for ten years."
    show dre scowl with dis
    m "Even if I knew where he'd gone-... you {i}really{/i} want him {i}back?{/i}"
    show dre flinch at jolt
    d "We {i}need{/i} him."
    show dre n with dis
    m "For {b}what?!{/b} Are there kittens that need vivisections or something?"
    show dre nm with dis
    d "He's not so bad."
    show dre n with dis
    m "He's {b}psychotic{/b}."
    show dre angry with dis
    d "You're one to talk."
    m "I'm just a landmine with a personality disorder. He's one temper tantrum away from apocalypse."
    show dre scowl with dis
    d "Jokes aside, he made me a promise."
    m "He lied."
    show dre angry with dis
    d "The apple doesn't fall far from the tree. You're the only person who can do this job."
    show dre n with dis
    m "I haven't seen [mc] for {i}five years!{/i}"
    show dre nm with dis
    d "You're a Blackrunner of spectacular talent, Mylo. He trained you well. If anyone can find him, you can."
    show dre n with dis
    m "Seriously, why do you {i}want{/i} him back?!"
    show dre sad with dis
    d "He may be the only chance for a cure."
    m "{size=18}Ugh... not this crap again...{/size}"
    show dre scowl at jolt
    d "It's important. I will not pass up a solution to the Affliction, no matter how vague a hope it may be. The last male birth was... what? Four years ago now?"
    m "Are the current Mating Troupes shy or something?! You can barely move for cocks in Illayla!"
    show dre nm with dis
    d "For now. But every generation, the ratio grows. The men we have are getting old. It has to end before it wipes us out for good."
    show dre n with dis
    d "I assume you know about [mc]'s vision?"
    show dre n with dis
    m "Vision? No, he cast a spell. That's what witches do."
    show dre angry with dis
    d "What spell?"
    m "Foresight. He dips into another headspace to see possible futures. Za'hna the Wise did it, too."
    show dre nm with dis
    d "A useful trick."
    show dre n with dis
    m "Hardly. He never perfected the spell while I was with him. Anything he sees is clouded."
    show dre angry with dis
    d "All the same, a vision of a cure was there. He felt it important enough to pursue. He promised me he'd return with it within the season. Then he disappeared."
    show dre n with dis
    m "Do you have {i}any{/i} idea how his witchcraft even {i}works?{/i}"
    show dre sad with dis
    d "No. I know it's too abnormal to understand. But I've no reason to doubt that power."
    show dre n with dis
    m "Then you should doubt {i}him.{/i} That pale-faced shit doesn't give two damns about you. It's adorable that you think you have any kind of leash on him."
    show dre scowl at jolt
    d "You and I both know he's been gone too long. Something's wrong. I need you to find him. Find the cure he promised. And bring them both home."
    "I throw my head back and laugh, shaking my head."
    show dre flinch with dis
    d "I didn't think you'd so easily abandon him. Was hunting a tyrant the best distraction you could muster after he left?"
    show dre n with dis
    m "I'm not {i}avoiding{/i} him. I'm just {i}waiting{/i}."
    show dre angry at jolt
    d "Then it's time to admit he isn't coming home by himself."
    show dre flinch with dis
    d "I know you had your fallings-out, but it {i}has{/i} to be you."
    show dre n with dis
    m "I don't give a damn about the Affliction. Let us all die. Let the Blackzones inherit our corpses and use them for grotesque puppet shows or whatever."
    show dre nm with dis
    d "Then don't do it for {i}us{/i}. Do it for {i}you{/i}."
    show dre n with dis
    m "...You have no idea what he {i}did{/i} to me."
    show dre sad with dis
    d "No. But I've spent five years watching you pretend not to care."
    show dre scowl with dis
    d "And, most importantly, I know you {i}want{/i} this."
    show dre n with dis
    m "It's-... not that easy."
    show dre smirk with dis
    d "Then allow me to appeal to your ego."
    show dre angry with dis
    d "Paint him the villain all you like, but you're not haunted by [mc]'s malice. You {i}miss{/i} it."
    show dre scowl with dis
    d "He {i}left{/i} you behind, Mylo."
    show dre scowl at jolt
    d "Are you going to let him get away with that?"
    show dre n with dis
    m "...No."
    show dre nm with dis
    d "Then the time for procrastination is over. Do something about it. Don't argue back. Don't tell me I'm wrong. And don't be smart."
    show dre angry with dis
    d "Just tell me I'm a bitch for forcing you to face him again and we can move on."
    show dre n with dis
    m "...You're a bitch."
    show dre smirk at jolt
    d "Excellent. Do you know where he is?"
    m "No. But I know where to start."
    show dre nm with dis
    d "That's all I ask."
    show dre n with dis
    m "I won't do it alone."
    show dre nm with dis
    d "Who do you need?"
    show dre n with dis
    m "Have a wild stab in the dark."
    show dre flinch with dis
    d "He won't go with you. I asked him long before I asked you. It seems he's as eager to avoid saving [mc] as you are."
    show dre angry with dis
    m "I'm more persuasive than you. I'll get him in."
    show dre nm with dis
    d "You'll fail. Loken is content to sit and do {i}nothing{/i}. Regardless of whether he'd agree, you don't have my permission. His students would be without their teacher."
    show dre n with dis
    m "Get Nitro and Takhi to step in for a while."
    show dre angry with dis
    d "They're unavailable. And it wouldn't be fair lumbering Nitro with twelve acolytes at once. They'd die out there."
    m "They'll cope. Most of them are older than I was when [mc] took me out."
    show dre nm with dis
    d "They don't have a witch watching their backs. And losing Loken would rob Illayla of the greatest Blackrunner in living memory."
    show dre n with dis
    m "Piss all over Aya's grave, why don't you? If you want me to get [mc] back, I need Loken. It's that simple."
    show dre scowl with dis
    m "Relax. I'll bring him back in one piece."
    show dre flinch at jolt
    d "...Fine."
    show dre nm with dis
    d "But he'll never agree. He's far wiser than you or I."
    show dre n with dis
    m "That's why he'll agree."
    m "There's one more thing I need."
    show dre nm with dis
    d "What's that?"
    show dre n with dis
    m "Ed."
    show dre snarl at jolt
    d "The {i}{b}otter?!{/b}{/i} Why?!"
    m "Don't hate. His tits are beautiful. Far shapelier than yours."
    show dre angry with dis
    d "...And the real reason?"
    m "I once watched him kill a pony with a single punch. I want {i}him{/i} guarding my back."
    show dre flinch with dis
    d "First you want Loken, now my best weaponsmith?"
    show dre scowl at jolt
    m "Eat shit. He was {b}my{/b} partner before {b}you{/b} got your claws in and shoved him behind a forge."
    show dre angry with dis
    d "{i}Yours...?{/i} It's been five years, Mylo. He gave up the mercenary life when you disappeared. He's moved on with his life."
    show dre scowl with dis
    m "What life? I've been away."
    m "Do you want [mc] back or not? Ed. And Loken. Or I'm out."
    show dre flinch with dis
    d "{i}Fine.{/i}"
    show dre nm with dis
    d "Any more questions before I order your release?"
    show dre n with dis
    m "...Does your cunt have fangs? I've always wondered."
    show dre smirk at jolt
    "..."
    d "Safe travels, Mylo."
    hide dre with dis
    "I offer no further sass as she turns briskly around and strides away."
    show bgblack with dis3
    "And there it is. She's done it again. Wrapped me round her little finger like a puppet on strings."
    "I hate that she's right, though. It turns out I'm not ready to die, but I don't think this road goes any further than that."
    stop background fadeout 3
    "Maybe the road less travelled won't be as bleak."
    pause 2
    play sound "audio/chapter_boom.ogg"
    scene bgvillageoutskirts
    play background "audio/village_atmos.ogg" fadein 3
    show start_flicker
    show image "images/fx/chapters/1.png" as chp1:
        subpixel True
        xalign 0.5
        yalign 0.5
        xanchor 0.5
        yanchor 0.5
        zoom 1.1
        linear 10 zoom 1.1
    pause 1
    show image "images/fx/chapters/1t.png" as chp1s:
        parallel:
            subpixel True
            xalign 0.5
            yalign 0.5
            xanchor 0.5
            yanchor 0.5
        parallel:
            zoom 1.1
            linear 10 zoom 1.2
        parallel:
            alpha 0
            linear 2 alpha 1
    pause 2
    pause 2
    hide chp1
    hide chp1s
    with dis_m
    pause 1
    "The Draconi clan. The place that fucks harder than a bear attack and smells like one too. You won't find a more bustling, bloated settlement."
    "Stacked structures. Bustling streets. Workers hammering away. Glints of old technology. Wardens keeping a watchful eye on it all."
    "And the {b}fucking chickens{/b}. They never shut the hell shut up."
    "I was a miserable shit growing up here. Bored and unfulfilled, like a frustrated babe sucking on a corpse's tit."
    "It's been a good few years since I was last here. The place hasn't changed much. People still float through the streets like turds bobbing down a serene river."
    "The Draconi are no different to anyone else in Illayla. Their entire existence depends {i}absolutely{/i} on the continued coherence of the lies they tell themselves."
    "After what happened here, they should've learned better."
    scene bgvillage with swipe
    "Fifteen years ago, a Demon breached the Blackzones and ripped through the place. Tore it all down, plucked people from their homes and split them apart like strips of bacon."
    "And it's all covered up. Fresh coats of paint and timber to hide the blood and bones."
    "Now it's the night never spoken of. An insult to everyone who died, and a stark reminder of why Illayla isn't worth saving."
    "Every lie affords another debt nobody can afford. Fear of the Blackzones has defanged them all."
    "...I once sucked the loveliest dick behind that storm shelter, though. Every cloud."
    scene bgvillagesquare with swipe
    "The market square. It's packed tighter than a whore's hole today. You have to twist and grimace as you weave through packs of traders plying worthless wares to worthless people."
    "I'm battered by their chatter. Snippets of conversations that make me cringe and roll my eyes."
    "{i}'That's the child of the smoke and flame. He's not a real Blackrunner.'{/i}"
    "{i}'None of them are. They're just scavengers. Demons aren't real.'{/i}"
    "{i}'I heard the Blackzones are just a myth Kaius created to keep control.'{/i}"
    "It's easy to move between people when most part to make way at the sight of you. They know who I am. Most know what the contraptions strapped to my waist can do."
    "Sometimes I pick a stranger at random and try to figure them out. Most people wear their hearts on their sleeves. I'm not sure why nobody else sees them the way I do."
    "As I'm squeezing through the dense crowds, someone crosses my sightline, and the reflex kicks straight in."
    play sound2 "audio/mv_start.ogg" noloop
    pause .6
    play background "audio/mylo_vision.ogg"
    show mylovision_f
    camera at mylo_vision
    show bgvillagesquare:
        matrixcolor SaturationMatrix(0)
    show crt_noise
    show mylovision at spin(30):
        subpixel True
        xalign 0.5
        yalign 0.5
        xanchor 0.5
        yanchor 0.5
    "{i}Not a local. Clothes too clean, face too blank. Too soft to be an outsider. Too upright to be an Ashlander. Scans the crowd without turning her head. Paranoid discipline.{/i}"
    "{i}Fingers twitch near her side every time someone walks by. Habitual reach for a blade she doesn't have anymore. Avoids eye contact. Jaw tight. Not happy being here.{/i}"
    "{i}Scar tissue on the calf. Burn wound. Severe limp. Landmine damage. Peripheral blast, not direct. Leg survived. Seen it before. Only one battle they were ever used in.{/i}"
    "{i}No visible weapon. Confident. Or careful. Concealed weapon? Pace doesn't suggest it. Boots: over-oiled, no dust – just walked into the clan grounds.{/i}"
    "{i}Tiny twitch in the jaw when she passes the chem trader. Withdrawal? Doesn't approach the fake stalls. Veteran user. Knows the difference.{/i}"
    play sound "audio/mv_end.ogg"
    pause .1
    play background "audio/village_atmos.ogg"
    show mylovision_f
    show bgvillagesquare:
        matrixcolor SaturationMatrix(1)
    hide crt_noise
    hide mylovision
    camera
    "Easy. Old war veteran. Sabre War. No love for the Draconi, clearly, so likely fought on Kaius' side but this is the only place she can get a decent fix."
    "Tch. Drevonia needs to start vetting her people better."
    "I pass by the stranger without a word, slinking between two oblivious traders arguing over the value of some worthless Salvage."
    "It's a short walk from the market to the blacksmiths. Just follow the stench of burning coal, sweat and bleeding metal."
    play background2 "audio/blacksmith_atmos.ogg" fadein 1
    stop background fadeout 1
    scene bgsmith
    show firem onlayer front
    show embero1 onlayer front
    with swipe
    "The heat blasts you from head to toe like a gunshot, soaking into your clothes in seconds. I can already feel my furry nuts getting moist and sticking to my leg."
    "It's one of three blacksmiths in the village. This is the smallest one. It deals in blades, mostly. That's where Ed's expertise really shines. There isn't a single weapon he doesn't know his way around."
    "I wasn't sure I'd find him, but an otter of his abnormal size is hard to miss. His velvet-furred face is buried deep in a haze of smouldering iron. I clear my throat loudly."
    m "Hey. I'm looking for someone to polish my sheath."
    show eds shock at centere1 with moveinleft
    "Ed turns before I've even finished the sentence. The look on his face tells me Drevonia didn't bother warning him I was coming."
    "I grin. There he is. My otter. Over eight feet of pure muscle and history. The only damn friend in this whole world I want."
    m "Miss me?"
    show eds scowl at jolt
    "Ed doesn't answer. He just {i}glares{/i}."
    "...Alright, I suppose he has every right to be a {i}bit{/i} cross."
    m "Surprised?"
    show eds angry with dis
    "With a clang, he drops the blade he's working on at the nearest bench and storms over to me."
    "I smile, and hold my arms out to receive his hug-"
    play sound "audio/ed_punch_ch1.ogg"
    pause .5
    hide eds with dis
    show image "images/fx/pain.webp" as pain:
        linear .3 alpha 1
        linear 2 alpha 0
    with hpunch
    m "{b}Argh!{/b}"
    "His fist slams into my stomach like a cannonball."
    "I double over and hit the ground, head spinning, gasping for breath, arm clutched around my stomach with the wind knocked out of me."
    show eds scowl at centere2 with dis
    m "{size=17}Ngh-... hnng... I-... I let you do that...{/size}"
    "Gods above, he hits {i}hard{/i}. And that was him holding back. Normally, the recipient tends to fall down, shit themselves and die."
    show eds scowl at jolt
    "Heads are turning to us, but Ed ignores it all and just {i}glares{/i}, fists tightened like he's itching to punch me again."
    show eds angry with dis
    e "{size=19}Five years, mate...{/size}"
    show eds scowl with dis
    e "{b}Five. Bloody. Years.{/b}"
    show eds snarl at jolt
    e "{b}One message!{/b} That's {b}all{/b} it would've taken to tell me you were alive!"
    show eds scowl with dis
    "I crawl to my feet, ignoring the feeling of my organs going to factory settings."
    m "{size=17}Ngh... {/size}are you {i}really{/i} that mad about it?"
    show eds shout at jolt
    e "You reckon you'd just-... walk in here and everything would be okay?! You-... you let me think-... for all this time?!" with hpunch
    show eds scowl with dis
    m "Let's face it, this is honestly not the worst thing I've done."
    show eds snarl at jolt
    e "{b}Tell me why!{/b}"
    show eds scowl with dis
    m "What do you mean, {i}why?{/i} Ashlander gangs were out of control. Someone had to-"
    show eds shock at jolt
    e "I don't care {i}'why'{/i} you disappeared! I mean... {i}{b}why?!{/b}{/i}"
    show eds wat with dis
    m "...Ah."
    "For an aggressively uncomfortable moment, I don't answer."
    m "Because-... I didn't want you involved this time."
    show eds shout at jolt
    e "We {b}always{/b} worked together! That was our {b}promise!{/b}" with hpunch
    show eds scowl with dis
    m "This was different. I-..."
    show eds sad with dis
    "I cut myself off, stealing a glance at the gawking faces around us. Ed does the same. When they get the hint and return to their work, I lower my voice to a calmer whisper."
    show eds wat with dis
    m "Besides, you would've just complained the whole time."
    show eds scowl at jolt
    "..."
    play sound "audio/ed_hug.ogg"
    pause .2
    hide eds with dis
    "Finally, he hugs me. It's painful, constricting and full of hate. I can't decide what hurts more – his affection, or his punch." with hpunch
    e "Bloody fuckin' hell, mate. I thought you were dead."
    show eds shock at centere2 with dis
    e "Why didn't you {i}tell{/i} me? You know I would've helped!"
    show eds wat with dis
    "I peel myself off of him, scratching a hand nervously through my dreadlocks. I've practiced this conversation so many times in my head, but right now I have no idea what to say."
    m "I'd only have dragged you down with me."
    show eds shock at jolt
    e "Then we'd both go under! You {i}know{/i} that!"
    show eds sad with dis
    "I glance behind him, nodding towards his forge."
    show eds n with dis
    m "Still smithing, then?"
    show eds blush2 with dis
    e "It was that or join a Mating Troupe."
    m "Maybe you should. Women irrigate their inner thighs just thinking about that gut-buster you got swinging."
    show eds roll at jolt
    e "Shut up. You know why it's not my thing."
    show eds wat with dis
    m "You were doing well as a merc. Should've kept it up."
    show eds angry at jolt
    e "{b}We{/b} were doing well, you mean. No way I was gonna' do it solo. I'm no fancy Blackrunner like you. What the hell else was I gonna' do?"
    show eds scowl with dis
    m "I, uhh... yeah."
    "..."
    show eds wat at jolt
    m "Oh! I got you a present!"
    "Ed's brow rises as I scoop a small package out of my pocket, handing it to him with a satisfied smile."
    "He takes it cautiously, his little otter-nose twitching as he sniffs it."
    show eds wat at jolt
    e "Is this salmon?"
    m "Yup. Fish. Otter food."
    show eds scowl at jolt
    "..."
    m "What's wrong? It's a snack."
    show eds roll with dis
    e "You forgot."
    m "What?!"
    show eds angry with dis
    e "There's one thing in the world I'm allergic to, mate, and it's-"
    show eds scowl with dis
    m "-{b}salmon!{/b} ...Right. Yeah. I-... {i}knew{/i} that! It was-... uh... a novelty gift. Y'know, like a-... chew toy, or something."
    show eds sad with dis
    e "Pfft. Thanks for trying."
    m "Cut me some slack. What kind of otter is allergic to {i}salmon?{/i}"
    show eds sad at jolt
    "He shakes his head at me and carries on working, indignantly ignoring me."
    "Unsure how to broach the subject of asking his help, I snatch a little dagger from his workbench. It's a few ounces too heavy on the point."
    m "This a client's?"
    show eds n with dis
    "Ed looks over."
    show eds nm with dis
    e "Oh. Yeah. Old lady dropped it off earlier. Wants it fixed up."
    show eds n with dis
    "I smirk, unsheathing the blade and inspecting it."
    show eds wat with dis
    "Then I slide it back into its casing and toss it to Ed. He catches it with a frown."
    m "Game on."
    show eds angry at jolt
    e "Oh, piss off."
    m "Why not? It's fun!"
    show eds scowl with dis
    e "It's a stupid game."
    m "You used to love it!"
    show eds roll with dis
    e "No, {b}you{/b} love it. I hate it. Makes me feel dumb."
    show eds scowl with dis
    "He slams the weapon angrily back on the table. I wince, but drag it back into my hands and twirl it idly, leaning against the nearest pillar."
    m "C'moooon. You can't stay mad at me forever."
    show eds roll with dis
    e "Pfft."
    show eds sad with dis
    "I yank the blade a few inches free, exposing the iron beneath."
    m "Handle's worn smooth only at the base. Thumb pressure marks. Reverse grip."
    show eds scowl with dis
    "He ignores me."
    m "Owner's right-handed."
    show eds scowl at jolt
    e "Uh huh."
    m "It's the blade curve – ground to favour an inward sweep."
    "I twirl the weapon so Ed can take it."
    m "Your turn."
    show eds roll at jolt
    e "Ugh."
    m "C'mon. Anything."
    show eds scowl with dis
    "..."
    show eds angry with dis
    e "It's-... sharp."
    m "Soooo...?"
    show eds angry with dis
    e "The lady who owns it likes sharp things."
    m "{i}Devastating{/i} insight."
    show eds roll with dis
    e "Eh. The handle's been coloured, too. It was a real cheap job though. You can see the paint flaking-"
    show eds n with dis
    m "-so the owner cared for it-"
    show eds nm with dis
    e "-but isn't well off-"
    show eds n with dis
    m "-or else she could've afforded a better job. That's why she gave it to {i}you{/i}."
    show eds shock at jolt
    e "You saying I'm {i}cheap?{/i}"
    show eds wat with dis
    m "You work for Drevonia. {i}Of course{/i} you're cheap."
    show eds scowl at jolt
    e "{size=17}Man, you haven't changed...{/size}"
    m "You haven't, either. You agreed to fix this lady's dagger and didn't ask for anything in return. You gotta' stop working for free."
    show eds blush with dis
    e "How could you {i}possibly{/i} know that?"
    m "It's obvious."
    show eds angry at jolt
    e "Obviously {i}not{/i}, smartass."
    show eds scowl with dis
    m "You're a busy smith, but you're {i}organized{/i}. Every item you have to work on today is lined up, in order, on {i}that{/i} table-"
    m "-except for {i}this{/i} dagger. Why, though? You'd never put it there haphazardly. You know this forge inside-out. When you need a tool, you know exactly where it is without looking."
    show eds wat with dis
    m "So, a stranger asks you to look at her dagger. You put it aside where you'll find it after your shift – you're too kind to refuse, and you didn't ask anything in return. If you had, you'd be working on it first. You always do commissions before favours."
    show eds roll at jolt
    e "Alright! Fine, I get it! {size=17}Always fucking showing off...{/size}"
    show eds n with dis
    m "If you're good at something, don't do it free."
    show eds wat with dis
    e "It's called {i}helping people{/i}. Y'know, {b}not{/b} being an asshat? People might like you more if you didn't piss them off so quickly."
    m "Ed, if {i}everyone{/i} likes you, probably isn't {i}you{/i} they like."
    show eds blush with dis
    "I wave the dagger in front of his face."
    m "C'mon, your turn. It was clearly important to its owner. Why's that?"
    show eds blush2 with dis
    e "Ugh. You've already figured it out..."
    show eds n with dis
    m "Don't assume that. I want you to try."
    show eds wat with dis
    e "...She probably... killed someone important with it? Doesn't want to let it go?"
    m "Ohh. Grief logic. Nice touch."
    show eds shock at jolt
    e "Wha? I never said grief-"
    show eds blush with dis
    m "You don't have to. You're projecting. It's adorable."
    show eds scowl at jolt
    "Ed's patience snaps. He scoffs and turns away from me, pouting like an angry child."
    m "Ah, c'mon. Admit it. You've {i}missed{/i} this."
    show eds roll with dis
    e "Five years is a long time to miss something, chap. Don't need your constant bullshit reminding me how much smarter you are."
    show eds scowl with dis
    m "I {b}am{/b} smart."
    show eds angry with dis
    e "Yeah, yeah. Bet you're thrilled the only person smarter than you is gone."
    show eds scowl with dis
    m "Funny you should mention him."
    show eds wat with dis
    "His head turns. I give him my warmest, sexiest smile."
    m "I'm going after [mc]."
    show eds shock at jolt
    e "...What?! You know where he is?!"
    m "I know where to start looking."
    show eds wat with dis
    e "Mate, {i}why?{/i} I thought you hated his guts? You and him both disappeared right after you had that falling out. What's going on?"
    m "Drevonia captured me."
    show eds sad with dis
    e "Ah shit. {i}That's{/i} why you're here... what happened?"
    show eds n with dis
    m "I went after Sylas. Remember him?"
    show eds nm with dis
    e "Hard to forget, chap."
    show eds n with dis
    m "He's dead. I shot him in the face, but Drevonia caught wind. She was waiting to spank me straight after. Wanted to lop my head off."
    show eds smile with dis
    e "So does everyone else, mate."
    show eds n with dis
    m "Tch. She spewed a bunch of shit about how I'd 'gone too far' pushing all those Ashlanders' shit in."
    m "But you know what she's like. Always got a plan stuffed up her ass. She wants me to find [mc]. I agreed."
    show eds wat with dis
    e "What does {i}she{/i} want with [mc]?"
    m "I'm guessing having a feared witch cosied up to you is good for security. She worked hard to suck up to him."
    m "More to the point though, before he straight up vanished from Illayla, he'd promised her a cure for the Affliction."
    show eds grin at jolt
    e "Ha. Fuck off."
    show eds n with dis
    m "..."
    show eds shock at jolt
    e "You're serious?! Mate, that's {b}huge!{/b} That could change everything!"
    m "Yeah, well, calm your beautiful tits. He's been gone five years."
    show eds roll at jolt
    e "{size=17}Ugh. Knew I shoulda' worn a shirt...{/size}"
    show eds nm with dis
    e "You think he's dead?"
    show eds n with dis
    m "You could march an army against that prick and [mc] could cut it down with a sideways glance. He's alive."
    show eds nm with dis
    e "So what happened to him?"
    show eds n with dis
    m "Fucked if I know. But I'm gonna' find him."
    show eds wat at jolt
    m "...What's that look for?"
    show eds angry with dis
    e "You {b}hate{/b} [mc]. You guys split, and {b}you{/b} disappeared to go murdering Ashlanders. Why do you want him back {i}now?{/i}"
    m "I hate my own head slightly less than I hate [mc]. I'd rather Drevonia didn't add it to her collection."
    show eds wat with dis
    e "Nah, I don't buy it. You're too stubborn to take orders from her."
    m "I mean, sure, Drevonia's a bitch, but she's right this time. He's not coming back by himself."
    m "Fucker thinks he can walk away and do whatever the hell he wants? Nah. I'll drag him back kicking and screaming."
    show eds sad with dis
    e "I don't get it. You and [mc] were tight. You used to worship the ground he walked on. What the hell happened?"
    m "Not important."
    show eds scowl at jolt
    e "What the hell? Since when did you keep secrets from me?!"
    m "Ugh. Look, I {b}need{/b} to find him, Ed. I don't give a shit about the Affliction, just {i}him{/i}."
    show eds wat with dis
    m "I wanna' look him in the eye and remind him of the mess he abandoned me in."
    show eds shock at jolt
    e "Whoa, whoa! You {i}sure{/i} this is a rescue job?"
    show eds wat with dis
    m "Nah. Nah, I won't kill him. Probably. Maybe. We'll see."
    show eds sad with dis
    e "Blimey, chap... that's pretty dark. You're really that bitter?"
    m "Five years of burning Ashlanders alive didn't help. So yeah, I'm {i}that{/i} bitter."
    show eds n with dis
    m "And, hey, if we happen to get that cure for the Affliction along the way? Bonus. But I'm just in it for him."
    show eds angry with dis
    e "You realise you pulled literally the same five-year disappearing stunt on me?"
    m "That was-... {i}different.{/i}"
    show eds roll with dis
    e "Uh huh."
    show eds scowl with dis
    m "I didn't want you getting hurt! Him, though? He's always up to something."
    show eds nm with dis
    e "So-... when are you leaving?"
    show eds n with dis
    m "Now."
    show eds shock at jolt
    e "Now?!"
    m "What's the use in hanging around?"
    show eds shout at jolt
    e "{b}You come back after all this time just to tell me you're leaving again?!{/b}" with hpunch
    show eds scowl with dis
    m "I can find him. I think I know where to start."
    show eds sad at jolt
    e "But... you {i}just{/i} got back. Stay a while."
    "I lean closer."
    m "You've been cooped up in this forge for a while. Really left the merc life behind?"
    show eds sad at jolt
    e "Didn't wanna' do it without you."
    m "We had some fun jobs together."
    show eds roll with dis
    e "Yeah. But smithing is peaceful. No one tries to kill me."
    show eds n with dis
    m "Mhm. Less danger."
    show eds nm with dis
    e "Right. Safer."
    show eds n with dis
    m "And no drama."
    show eds roll with dis
    e "I can keep to myself."
    m "The quiet life."
    show eds sad with dis
    e "Not like you."
    m "But I could run into trouble on this job."
    show eds sad with dis
    e "Definitely. Bandits. Informed. Bounty hunters on your tail."
    m "Might have to throw hands."
    show eds sad at jolt
    e "You've got guns."
    m "Yeah, but {i}you're{/i} good at throwing hands."
    show eds blush2 with dis
    e "Eh. I've got a decent punch."
    m "Don't be modest. You throw the {b}best{/b} punch."
    show eds sad at jolt
    e "Yeah, well. I already punched {i}a lot{/i} of people working with you. Enough for a lifetime."
    "..."
    show eds blush with dis
    m "Wanna' punch some more?"
    show eds grin at jolt
    e "Oh, {b}fuck{/b} yes!" with hpunch
    hide eds with moveoutleft
    "Tools clang down on the table. Ed throws his duties aside and scrambles to fetch his belongings. He shouts deeper into the forge at the other smiths still at work."
    e "Oi, chaps! I gotta' take off!"
    "The others turn and stare, baffled, but Ed ignores them. He barrels over to me, smug and satisfied, giving my shoulder an affirming punch."
    show ed smile at centere1 with moveinleft
    e "Alright, geezer. Let's go get [mc]."
    show ed n with dis
    m "I love you, fuckface."
    show ed nm with dis
    e "Doesn't mean I've forgiven you for ghosting me."
    show ed n with dis
    m "I'll make it up to you. We'll bang, okay?"
    show ed roll at jolt
    e "Shut up."
    show ed nm with dis
    e "We can stop by my place and pick up some stuff for the journey."
    show ed n with dis
    m "You still at the Shack?"
    show ed nm with dis
    e "Hell no. Traded that place after you left."
    show ed wat with dis
    m "What?! That was {i}our{/i} crib!"
    show ed angry with dis
    e "Mate, it {i}reeked.{/i} And I didn't wanna' live alone. Got some folks sharing a new place with me."
    show ed n with dis
    m "You made new friends...?"
    show ed roll at jolt
    e "Don't get jealous."
    show ed angry with dis
    m "I'm not jealous. Not at all. Hypothetically, how much of their blood do they strictly {i}need?{/i}"
    show ed angry at jolt
    e "No murdering my friends."
    hide ed with dis
    "Ed finally grins, giving another shoulder punch, then excitedly leads me away."
    play background "audio/village_atmos.ogg" fadein 1
    stop background2 fadeout 1
    scene bgvillagesquare
    hide firem onlayer front
    hide embero1 onlayer front
    with swipe
    m "So that's really all it took?"
    show ed nm at centere2 with dis
    e "What?"
    show ed n with dis
    m "You. Joining me, after all this time."
    show ed grin at jolt
    e "Mate, really? You, going on a dangerous quest to find a lost witch? You should've led with that! {i}Of course{/i} I'm in!"
    show ed n with dis
    m "Thought you'd try and finish your shift for the day."
    show ed nm with dis
    e "Nah. I've been sat around that bloody forge hoping you'd come and take me away for five years. I'm not waiting any longer."
    show ed n with dis
    m "And to think Drevonia thought you'd {i}moved on.{/i}"
    show ed smile at jolt
    e "What, me and you? Fuck off."
    scene bgedhome with swipe
    m "This is your place?"
    show ed smile at centere2 with moveinright
    e "Yeah! Did it up myself!"
    show ed wat with dis
    m "...Are those {i}flowers?{/i}"
    show ed roll at jolt
    e "No, they're thermite bombs... {w}{b}yes{/b}, they're fucking flowers, you numpty!"
    show ed wat with dis
    m "It's not the Shack."
    show ed shout at jolt
    e "The Shack was a shithole!"
    show ed scowl with dis
    m "It was {i}our{/i} shithole..."
    show ed roll with dis
    e "{b}You're{/b} the one that left. Fuck the Shack. And fuck you."
    m "In what order?"
    show ed angry with dis
    e "C'mon, I'll introduce you to my house mates. Just don't be {i}too{/i} much of a dick to them."
    show ed n with dis
    m "No promises are made."
    play sound "audio/ed_door.ogg"
    "Ed pushes the door open, poking his head inside."
    show ed nm at jolt
    e "Hey, Vinnie! Kari! You in?"
    show ed wat with dis
    "Nobody replies."
    show ed nm with dis
    e "Guess they're out."
    show ed n with dis
    m "For the best."
    hide ed with moveoutright
    "Ed darts inside. I fold my arms, leaning against the doorframe and keeping an eye out. Inside, I hear Ed rummaging around. His bellowing voice rumbles from within."
    e "How long we gonna' be travelling?"
    m "A month at least. Maybe a season. Depends how far he's gone."
    e "You got a bedroll?"
    m "Don't need one."
    e "Mate, don't sleep on the ground! You'll put your back out!"
    m "You once put your back out shitting too hard."
    e "It wasn't that! I slept on it funny!"
    show ed n at centere2 with moveinright
    "Ed reappears at the door, dumping enough bedding on the ground to tuck a small army in at night."
    m "Why do you need {i}three{/i} pillows?!"
    show ed wat with dis
    e "You said it's gonna' be a long trip. I might need a spare."
    m "We need to travel light. Just essentials."
    show ed roll at jolt
    e "Alright, hang on."
    hide ed with moveoutright
    "He disappears back inside-"
    show ed n at centere2 with moveinright
    "-and reappears moments later."
    m "What the hell is that?"
    show ed nm with dis
    e "It's a cooking stove, you muppet. We're going to be travelling all day. We'll be hungry."
    show ed wat with dis
    m "We don't need it!"
    show ed angry with dis
    e "But it's for soup. In case the meat roasting goes wrong."
    m "How can roasting meat go wrong? It's just {i}fire{/i} and {i}meat.{/i}"
    show ed scowl with dis
    m "Anyway, you're keeping your vile otter paws away from the cooking. I don't need another three days of aggressively spewing my guts up."
    show ed roll at jolt
    e "Ugh, fine!"
    hide ed with moveoutright
    "He ducks back inside again."
    show ed n at centere2 with moveinright
    "Then, after I hear him turning things inside out, he comes back with-"
    show ed wat with dis
    m "How many toothbrushing sticks do you need?!"
    show ed nm with dis
    e "I dunno'. Like, fifty? How many have you got?"
    show ed n with dis
    m "One."
    show ed shout at jolt
    e "Ugh, mate! Gross!"
    show ed scowl with dis
    m "I always forget. Too busy jerking off."
    show ed roll at jolt
    "He grunts in annoyance, throwing a stack of the sticks back into the house before darting back inside."
    hide ed with moveoutright
    "Gods, we'd need a wagon if Ed had his way..."
    show ed n at centere2 with moveinright
    m "Oh, {b}come on!{/b} Is that {b}soap?!{/b}"
    show ed wat with dis
    e "Yeah? So? I don't wanna' stink."
    m "We're sleeping rough! You're {i}gonna'{/i} stink! Are those tiny little shampoo bottles?!"
    show ed smile at jolt
    e "Yeah! Cute, aren't they?"
    show ed wat with dis
    m "I'm going to push each one delicately up your tight, beautiful ass."
    show ed angry with dis
    e "Pfft, you'd probably get laid more if you used shampoo."
    m "For your information, the reason no one fucks me is because of my {i}personality.{/i}"
    show ed blush2 with dis
    m "Ed, loosen up. We're going below the Spine. Leave all this behind. You'll thank me."
    show ed shout at jolt
    e "{i}Fine!{/i}"
    show ed angry with dis
    "Ed slams the door shut in a huff, grabs another toothbrushing stick from his pile and stuffs them into a pocket."
    show ed n with dis
    m "You good? Got everything?"
    show ed nm with dis
    e "Got everything."
    show ed n with dis
    m "Got one more stop to make before we head out."
    show ed nm with dis
    e "C'mon, then. We're wasting the light."
    show ed n with dis
    "I scowl at him, the irony flying straight over his stupid, adorable head."
    "I turn to leave-"
    show ed shock at jolt
    e "Wait!"
    show ed n with dis
    "Ed spins around, turns back and grabs another toothbrushing stick from his pile, adding it to his pocket."
    show ed grin at jolt
    e "Okay. Now we're good."
    show ed n with dis
    m "You're a dork."
    show ed smile with dis
    e "You'll thank me!"
    m "Uh huh."
    scene bgvillageoutskirts with swipe
    m "So, aside from smithing, you been alright?"
    show ed n at centere2 with moveinright
    "Ed holds his hand out and shakes it in a 'so-so' fashion."
    show ed nm with dis
    e "It's been dull without you. I get up, do my shift, hang out with people then sleep and do it again."
    show ed n with dis
    m "That's why I hate this place."
    show ed smile at jolt
    e "It's not so bad. I mean, come on, look at all those chickens!"
    show ed n with dis
    m "So no merc jobs? At all?"
    show ed sad with dis
    e "Naaah. It wouldn't have been the same. Not like the good times."
    show ed n with dis
    m "Me and you. Against the world. Taking cock and sucking lives."
    show ed blush2 with dis
    e "We didn't suck lives- I mean, {b}take{/b} lives. We helped people."
    show ed n with dis
    m "{i}You{/i} helped them. I shot people and blew stuff up."
    show ed smile with dis
    e "Ahh, c'mon! Not always!"
    "Ed gives my head a playful ruffle. If anyone but him does that, they get shot."
    show ed grin with dis
    e "Remember the job we did at Razorback?"
    m "The Blind Shaman job?"
    show ed smile at jolt
    e "Nooo, the Warden's Sister job! You saved her life!"
    m "You're remembering that wrong."
    show ed grin at jolt
    e "No, you found the missing evidence and stopped her getting executed!"
    show ed blush with dis
    m "No, Ed, I {i}ensured{/i} it."
    show ed blush2 at jolt
    e "Oh... oh yeah."
    show ed nm with dis
    e "I wanna' hear all about it, by the way. What you did over those five years. Every detail."
    show ed n with dis
    m "You really don't."
    show ed nm with dis
    e "Why not? How many did you take out?"
    show ed n with dis
    m "Couldn't say. I lost count."
    show ed angry at jolt
    m "...Ugh. Don't say it."
    show ed sad with dis
    e "I wish you'd come to me."
    m "Oh. No punch on the shoulder for all the murdering?"
    show ed roll at jolt
    e "Mate, get over yourself. It's like you don't know me at all."
    show ed n with dis
    m "Right. I forget how much of a brutal motherfucker you can be when you've got a nark on."
    m "But the Ashlander thing was-... I needed to do it alone."
    show ed angry with dis
    e "Yeah, but like... why? Why go after Ashlanders in the first place?"
    m "They prey on vulnerable travellers and make the Blackzones even worse. Why {i}not?{/i}"
    show ed blush2 with dis
    e "It's just-... y'know, [mc] disappears and you just run off to start a one-man war. Random."
    m "I was bored."
    show ed grin at jolt
    e "Ahh. Mental breakdown. Knew it."
    show ed n with dis
    m "I don't wanna' talk about it."
    show ed nm with dis
    e "You think I can't break you?"
    show ed wat with dis
    m "Break my hole, otter."
    show ed blush2 at jolt
    e "Ugh..."
    play background2 "audio/outdoor_atmos.ogg" fadein 2
    stop background fadeout 2
    scene bgmountains1 with dis_m
    "Ahhh, summer. The sun is smiling. The birds are singing. The bees are fucking the flowers. The faint smell of rotting flesh and pig shit floats through the air like a tender morning kiss. It's magical, really."
    "I've been in the Blackzones almost exclusively for the last five years. Can't say I've missed how disgustingly twee it is ashore."
    "When [mc] first took me away from here, I missed it at first. By the time we returned, I couldn't wait to leave again."
    "No matter what I get up to, I never seem to escape this place. It always claws me back. I hate it. The people, the mountains, the birds with their shitty sing-song chirps."
    "The sooner we're in the Hushed Lands, the better."
    show ed sad at centere2 with moveinright
    e "So. [mc]."
    m "Yeah. [mc]."
    show ed nm with dis
    e "Can you, like... run it all by me? How did curing the Affliction end up with him disappearing?"
    show ed n with dis
    m "You know how I kept disappearing during the merc years?"
    show ed wat with dis
    e "Yeah. For Blackrunner stuff. Why?"
    show ed n with dis
    m "Finding a cure was on [mc]'s to-do list for a long time. We never really gave it our full attention, though. We had so many other things we wanted to do."
    m "He showed up every now and then to drag me along for another lead. A Zephyr text. An old ExoTech bunker. One of his dad's old hideouts. Ten years we kept digging around."
    m "He ended up becoming a real know-it-all for Old Knowledge. His father was a scientist, and he left a lot of stuff behind. He wrote a few books. We used to read them together."
    show ed blush2 with dis
    e "Mate, it still freaks me out that you can read. And write. It's like some kinda' magic."
    m "[mc] taught me. To be honest, I didn't do the brainy stuff."
    show ed angry with dis
    e "You don't think reading and writing is brainy?"
    m "Compared to the big-balls science [mc] got into? Nah. I mostly just fixed up old tech for him, shot people and only {i}occasionally{/i} spunked up the bed. We were a good team."
    show ed sad with dis
    e "I thought {i}we{/i} were a good team..."
    show ed n with dis
    m "We were. But with [mc], it was more-... high stakes. We were out to change the world. He had ambitions that'd make your butthole pucker."
    show ed smile with dis
    e "Try me."
    show ed n with dis
    m "Curing the Affliction. Finding lost humans. Creating Demon-killer weapons. Rediscovering lost knowledge. Learning more about the Cascade. You name it, we tried it."
    m "He once came to me after he'd got a tip from a bandit group out there about an ExoTech bunker. They'd been looking into ways to reverse the effects of being Informed."
    show ed shock at jolt
    e "Whoa, that's huge! Did you guys crack it?"
    m "Nah. But [mc] did learn a whole lot about what causes it."
    show ed wat with dis
    m "Then there were the weird jobs. Sometimes he had me help with stuff I didn't even know the end goal for. He was getting more powerful every time I saw him."
    show ed nm with dis
    e "Didn't that scare you?"
    show ed n with dis
    m "No. I knew about his witchcraft. No matter how evil his magic was, I adored that furless cumrag."
    show ed nm with dis
    e "I remember when you left with him for the first time to start your Blackrunner training."
    show ed n with dis
    m "It was easy back then. We went wherever we wanted. Didn't have a set agenda. I was too young to care about the big picture. Just wanted to impress him."
    m "My training was kinda' done after a few years, but I wasn't ready to go solo. When [mc] wasn't around, I wanted my best otter at my side."
    show ed smile with dis
    e "The mercenary years. We were unstoppable."
    m "Still are."
    show ed nm with dis
    e "So, you and [mc]. On top of the world. What happened? Do you know why he disappeared?"
    show ed n with dis
    m "It was right after we split. I walked out. Told him I never wanted to see his ass again."
    m "Couple months later? He's gone."
    show ed nm with dis
    e "Gone where?"
    show ed n with dis
    m "That's where it gets freaky. At the time, the Affliction was getting bad. Curing that had been our priority."
    m "Before I left him, [mc] talked about doing a ritual."
    show ed wat with dis
    e "A... ritual? You're gonna' have to break that down for my non-magic brain, chap."
    m "It's called foresight. We'd exhausted every possible lead on a cure, so his magic would point him vaguely in the right direction. Terrible idea."
    show ed nm with dis
    e "What was terrible about it? He gets a free shortcut. Everyone wins."
    show ed n with dis
    m "Magic isn't {i}free{/i}. Or cheap. It's much easier just to look for the hammer yourself."
    m "Didn't stop [mc], though. No idea what he saw. I was gone by then. But he told Drevonia he'd found the answer. Then he high-tailed out of this shithole without a backwards look."
    show ed wat with dis
    e "Weird. [mc] always seemed like a nice bloke."
    m "Don't."
    show ed nm with dis
    e "...Don't what?"
    show ed n with dis
    m "Don't do that. Don't give him any credit. There's {i}always{/i} an ulterior motive with him. That son of a bitch would eat his own kids. Fucking two-faced bitch. Gods, I hate him."
    show ed roll at jolt
    e "Mate, you're such a whiny little asshole."
    show ed scowl at jolt
    m "{bt=3}YoU'rE SuCh A wHiNy LiTtLe AsShOlE.{/bt} That's {i}you{/i}. That's what {i}you{/i} sound like."
    show ed angry with dis
    e "I wouldn't push me to turn back so quick. I'm still mad at you."
    show ed wat with dis
    m "I'm sorry, I'm sorry, I'm sorry, I'm sorry, I'm sorry, I'm-"
    show ed shout at jolt
    e "Okay, okay! Shut up!"
    show ed blush2 with dis
    m "You forgive me though?"
    show ed nm with dis
    e "I'm {i}here{/i}, aren't I? You could've come to me any time, mate. I'm not some legendary gang-killer like you, but I still woulda' stuck it out with you."
    show ed n with dis
    m "It was just killing. I didn't want you getting all mushy about it."
    show ed roll at jolt
    e "{bt=3}I DiDn't WaNt YoU gEtTiNg AlL mUsHy AbOuT iT.{/bt}"
    m "Nice. Mature."
    show ed nm with dis
    e "Soo... you really don't know where [mc] went?"
    show ed n with dis
    m "I know where to look. We had a hideout in the Hushed Lands. It's where he did all his research. Practiced his witchcraft. That's where he went first."
    show ed wat with dis
    e "You sure?"
    m "Positive. I can't explain now. You'll understand when we get there."
    show ed scowl at jolt
    e "Mate, don't {b}do{/b} that."
    m "Do {i}what?{/i}"
    show ed roll at jolt
    e "{bt=4}'Ohhh I'm so cryptic and cool and you're too fatuous to comprehend my supreme plan.'{/bt}"
    show ed angry with dis
    m "I don't {i}do{/i} that. And if I tell you now, you'd shit yourself. Just wait. That's all."
    show ed nm with dis
    e "Fine. But in return, you tell me what happened with you and [mc]."
    show ed n with dis
    m "I told you to stop asking."
    show ed shock at jolt
    e "Mate, what the fuck?"
    m "What?!"
    show ed wat with dis
    e "Why are you holding out on me?"
    m "I don't want to talk about it!"
    show ed shock with dis
    e "Why not?! We used to talk about everything!"
    show ed wat with dis
    m "Things changed."
    show ed sad with dis
    e "What changed?! C'mon, Mylo. It's {i}me{/i}. We're a team."
    m "Just-... leave it."
    show ed scowl at jolt
    e "You've {i}never{/i} kept your mouth shut over anything with me before."
    m "Get used to it. Focus on the job."
    show ed sad with dis
    m "There's just one more thing we need to collect before we head out."
    scene bglodgeext with swipe
    m "Here goes nothing."
    e "Mate, are you {i}sure{/i} about this?"
    m "We're gonna' need Loken. [mc] won't listen to me."
    m "Besides, we'll need a grown-up to come along. Y'know, to feed us. Clean us. Make sure we don't die."
    scene bglodgedoorday with swipe
    "Ed folds his arms and leans against the doorframe."
    show ed wat at centere2 with moveinright
    e "Try and be a {i}little{/i} less-... yourself."
    show ed n with dis
    play sound "audio/ldoorknock1.ogg"
    "I wink, offering my snarkiest of grins, before knocking three times."
    "No answer."
    play sound "audio/ldoorknock2.ogg"
    "I knock again. Nothing." with hpunch
    show ed nm with dis
    e "Maybe he's out?"
    show ed n with dis
    m "No, he's in. Door's locked."
    show ed roll at jolt
    e "That means he's {i}out{/i}, you pleb."
    show ed n with dis
    m "He only locks the door when he's {i}in{/i}."
    "I tug a small, angled fishhook from my pocket and jam it into the empty keyhole, twisting and churning it against the lock."
    show ed wat with dis
    e "Seriously?"
    m "It's quicker."
    "There's a click, then a deep metallic clunk as the lock gives way."
    m "Two minutes."
    show ed smile at jolt
    e "I wanna' come in too."
    show ed n with dis
    m "...Why?"
    show ed nm with dis
    e "I've never seen his home. I'm curious."
    show ed n with dis
    m "It stinks of stale dog. What's there to see?"
    show ed blush with dis
    e "Yeah, but it's {i}Loken!{/i} He's the {b}Whisperer!{/b} Total legend!"
    m "{size=18}Ugh, here we go...{/size}"
    show ed smile at jolt
    e "He saved all of Windchill from that pack of Informed last year! He actually {b}tamed{/b} them!"
    show ed wat with dis
    m "It was {b}twelve.{/b} Twelve Informed. He didn't {i}tame{/i} them, he just slow-walked backwards while the morons stumbled after him."
    show ed angry with dis
    e "I heard it was at least a hundred. And he was {i}singing{/i} to them."
    show ed blush with dis
    m "Don't believe everything you hear."
    show ed smile at jolt
    e "What about those Draconi traders who got lost in the Blackzone last season?"
    m "What about them?"
    show ed grin at jolt
    e "Loken shows up and makes the Demon stalking them back off! He actually {i}scared{/i} it away! That's gotta' be some Blackrunner magic, right?"
    show ed blush at jolt
    m "It's not magic. He carries a dead Infant-core around with him."
    show ed wat with dis
    e "A {i}what?{/i}"
    m "It's their {i}brain{/i}. Sometimes the others sense it and decide they don't want to tangle with their own kind."
    show ed shock with dis
    e "Whoa! Where'd he get that?! And why don't all you Blackrunners have one?!"
    show ed wat with dis
    m "Carmine, apparently. And, firstly, you have to be butt-fuck nuts to get one. Secondly, carrying one is a good way to end up insane."
    show ed nm with dis
    e "So why isn't Loken insane?"
    show ed blush at jolt
    m "Cos' he's a freak, that's why! Do you have to gush over him every time? You already know what he's like. He was one of our teachers when we were kids."
    show ed blush2 with dis
    e "Yeah, but it's different now. He's just-... I dunno'. A lot of people look up to him."
    m "You want that fuck-puppy's bone in your hole, huh?"
    show ed shout at jolt
    e "What?! {b}No!{/b} I've always just admired him!"
    show ed blush2 with dis
    m "You can lick his knot later. Let me handle getting him on board."
    show ed angry with dis
    e "Pfft. Want me to come and save your ass when he starts strangling you?"
    m "Don't you dare. It's the only way I can get off."
    hide ed with dis
    play sound "audio/ldoor1.ogg"
    "I push the door open and head inside."
    play sound "audio/ldoor2.ogg"
    scene bglodgedawn with swipe
    play background "audio/lodge_atmos.ogg" fadein 1
    stop background2 fadeout 1
    "Nothing's changed. The place is a garbage dump of Salvage, all organised and tempered with the efficiency of a duck with a shovel. Nitro would have an emotional breakdown if he saw this mess."
    "Piles of firewood, neatly cut into strips, lie in rows next to the unlit oven. A chunk of half-eaten salted ham sits on a wonky table, with a rusted cutting-knife standing upright with its tip buried in the wood."
    "I tiptoe into the stench of rust, salt and {i}dog{/i}. An oversized lump occupies one half of the tattered bed, the covers rising and falling with the breathing of a slumbering dog."
    "I leave him to his beauty sleep for now, instead carefully navigating my feet through the minefield of {i}utter{/i} shit scattered on the floor. Silent as the grave."
    "I reach Loken's workbench. Pots of powdered chemicals, half-assembled gadgets and overused tools sit idle. I snatch a few of the pots, opening and sniffing them one by one."
    "{i}Sodium bicarbonate.{/i} Tacky, but fair. Smells off."
    "{i}Ammonium nitrate.{/i} Hah, he actually took my advice? Surprising. And also smells off."
    "Ohh, and {i}sugar!{/i} I tip the pot up and sprinkle some into my mouth. I've got a sweet tooth. Don't hate."
    l "{size=50}{b}Out!{/b}{/size}" with hpunch
    play sound "audio/plate_smash.ogg"
    pause .2
    "I {i}duck{/i}. A porcelain plate flies over my head, no doubt wondering what the fuck it did to deserve this shit, before smashing into pieces against the wall where my head had been moments ago." with hpunch
    show loken scowlm at centerl2 with moveinleft
    m "Your sugar tastes off."
    show loken snarl at jolt
    l "{b}Leave!{/b}"
    m "I just {b}got{/b} here!"
    show loken scowl at jolt
    "Loken stomps over, looming above me with his full height. He grabs me by the throat."
    m "Ack! Careful! I need that to breathe!" with hpunch
    show loken scowlm with dis
    l "You are leaving."
    show loken scowl with dis
    m "Hey- argh! Drevonia sent me!"
    show loken scowl at jolt
    l "No."
    show loken shock at jolt
    "With a twist and a little pain on my part, I break free. Loken tries to grab me again, but I dash back and out of his reach."
    show loken roll at jolt
    m "Ha! Too slow!"
    show loken scowlm with dis
    l "You do {b}not{/b} enter my home uninvited. You {i}knock{/i}."
    show loken scowl with dis
    m "You didn't answer!"
    show loken shout at jolt
    l "I was not awake!"
    show loken scowl with dis
    m "I could've cockslapped you in your sleep. My restraint deserves a handjob at least."
    m "Aren't you at least a {i}bit{/i} happy to see me?"
    show loken scowl at jolt
    l "No."
    m "Ugh, everyone's in such a bad mood. Ed punched me. You threw a plate at my head. Drevonia locked me in her sex dungeon."
    show loken scowlm with dis
    l "You abandoned your path."
    show loken wat with dis
    m "Oh, come on, that was five years ago. Get over it."
    show loken snarl at jolt
    l "You will leave. {b}Now.{/b}"
    show loken scowl with dis
    m "Gods, who pissed in your hole this morning? Feels like you'd be happier if Drevonia had gifted you my severed cock on a stick."
    show loken scowlm with dis
    l "I have been following your actions since your disappearance. I know you have been hunting Ashlander gangs. You have left many dead. It is {b}not{/b} the path we trained you for. It is not the path of a Blackrunner."
    show loken scowl with dis
    m "{i}You?{/i} Of {i}all{/i} people? Taking the Ashlander side? You hate them more than I do. I did you a favour."
    show loken scowlm with dis
    l "No. You believe you have made a difference in these five years. You believe you are changing things for the better. But you have not."
    show loken sad with dis
    l "Other warlords taken the place of those you have killed. You have sown blood, terror and fire. Only this, and nothing more."
    show loken nm with dis
    l "I know this path. It is the path of a killer. Once you have dug yourself into this hole, you will not be able to climb out of it."
    show loken sad with dis
    l "It is a very deep hole."
    "{i}{size=18}Don'tmentionhismother don'tmentionhismother don'tmentionhismother don'tmentionhismother...{/size}{/i}"
    show loken scowlm at jolt
    l "You will draw bounty hunters to my home. That is why you will leave. Now."
    show loken scowl with dis
    "Honestly, I've been hinging my plan on him being a heartbroken wreck over the loss of his precious human. But here he is – stubborn as a mule and thick as pig-shit."
    m "Just hear me out, will you? You're right."
    show loken n with dis
    "I pause, visibly hesitating before lowering my voice."
    m "I didn't-... come here about Ashlanders. I thought-..."
    show loken blush with dis
    "Loken's ears flick up, sensing the change of tone."
    m "I thought I was-... doing good, okay? But I-..."
    "I sniffle. My lip quivers."
    m "-I was {i}wrong.{/i} And you're-... you're the only person left I ever looked up to."
    m "Drevonia wants me dead. There're people looking for me. I-... I have... I have no-one else to go to."
    show loken sad with dis
    "..."
    show loken sad at jolt
    l "Mylo."
    show loken scowlm at jolt
    l "Your lies are pathetic."
    show loken scowl with dis
    m "Aw, {b}c'mon!{/b} Everyone else melts when I play sad Mylo! Where's your empathy? Do you even have emotions in your cold, dead heart?" with hpunch
    show loken scowl at jolt
    l "Out. Now."
    m "I'm going after [mc], okay?!"
    show loken wat with dis
    l "...Explain. Quickly."
    m "Drevonia's forcing me."
    show loken roll at jolt
    l "Explain again. This time, be honest."
    show loken scowl with dis
    m "Aren't you even a {i}little{/i} keen to get him back? It's not like there's anything else you can knot that has the anal grip of a vice."
    show loken snarl with dis
    l "Keep saying these things and there will be an injury."
    show loken scowl with dis
    m "She wants the cure for the Affliction. The one he promised."
    show loken scowlm with dis
    l "[mc] walks his own path. I will not interfere."
    show loken scowl with dis
    m "Five years, and you're just {i}fine{/i} with that? Bullshit."
    show loken roll with dis
    l "He will return when he is ready. Now you will leave."
    hide loken with dis
    "Loken begins ushering me to the door."
    m "Hang on!"
    l "Out."
    m "You're supposed to run out and rescue him! Go and save your stupid sex rat!"
    l "We are done."
    m "Bullshit {i}we're done!{/i} You kept tabs on me for five years – what about {i}him?{/i}"
    l "[mc] cannot be found when he does not wish to be. You know this."
    m "That motherfucker {i}ditched{/i} us!"
    l "No. It is you who abandoned [mc]."
    m "I didn't-... okay, fine! Yeah, I walked out on him! But I was still {i}here!{/i} I was planning on going back to him, but {b}he{/b} fucked off and left proper before I could! Didn't even say goodbye!"
    "My back hits the door. He goes to open it, but I block it with my foot."
    show loken wat at centerl2 with dis
    m "You should be champing at the bit to get him back!"
    show loken scowl at jolt
    l "No. I am trusting [mc]. He will come back by himself."
    m "I'm not letting him get away with leaving us in this shithole!"
    show loken nm with dis
    l "You are not doing this for justice."
    show loken n with dis
    m "Ohh, cos' you know me so well."
    show loken sad with dis
    l "I {b}do{/b} know you, Mylo. You have carved the Blackzones up with smoke and flame to hide your pain."
    show loken scowlm with dis
    l "And now Drevonia has convinced you that finding [mc] will support her goals. It will not. He needs more time."
    show loken scowl with dis
    m "Face it, Loken – [mc] left you."
    show loken scowl at jolt
    l "No. We must wait."
    m "Oh yeah? Let's see how that's going for you."
    play sound2 "audio/mv_start.ogg" noloop
    pause .6
    play background "audio/mylo_vision.ogg"
    show mylovision_f
    camera at mylo_vision
    show bglodgedawn:
        matrixcolor SaturationMatrix(0)
    show loken scowl
    show crt_noise
    show mylovision at spin(30):
        subpixel True
        xalign 0.5
        yalign 0.5
        xanchor 0.5
        yanchor 0.5
    m "Bed. Sunken on one side. Your side. You don't sprawl, even though you're big. Small bed. You're keeping [mc]'s side clear."
    show loken wat at jolt
    m "Spare pillow. Laid sideways. Crumpled. Squeezed. You hold it in your sleep. A substitute."
    show loken scowlm at jolt
    m "Then there's your fur: windswept. Stains on your leggings: damp grass, but the days are dry right now. You sit outside at night watching the stars, waiting for him to come back-"
    play sound "audio/mv_end.ogg"
    pause .1
    play background "audio/lodge_atmos.ogg"
    show mylovision_f
    show bglodgedawn:
        matrixcolor SaturationMatrix(1)
    hide crt_noise
    hide mylovision
    camera
    show loken snarl
    l "{b}Enough.{/b} This is not the time for your deductions. They do not impress me."
    show loken roll with dis
    "He moves away, turning his back on me to sulk by the unlit fireplace."
    m "He must've talked to you before he left."
    show loken nm with dis
    l "He did."
    show loken n with dis
    m "And...?"
    show loken nm with dis
    l "He had discovered something through his sorcery. He was not sure what, but he knew it was important."
    show loken n with dis
    m "Something about the Affliction?"
    show loken nm with dis
    l "Perhaps. He stayed one night. We said our farewells. He did not know how long he would be gone."
    show loken n with dis
    m "But {i}where?{/i} Where did he go?"
    show loken scowlm with dis
    l "I do not know. He told me he was not sure how long he would be gone, but that he would return. I decided to trust in his judgement."
    show loken scowl with dis
    m "And you're too stubborn to admit that you shouldn't have. All he does is lie, Loken. You know how dangerous he is."
    show loken wat with dis
    l "He is no more dangerous than you. [mc] is not the monster you are pretending he is."
    m "Do you have {b}any{/b} idea how many people he's killed?!"
    show loken nm with dis
    l "We are all killers in this path."
    show loken wat with dis
    m "Tch. Right. You don't know shit. I knew him way better than you."
    show loken scowlm with dis
    l "Perhaps. But it does not change things. I will continue to be patient. [mc] will explain himself when he returns."
    show loken scowl with dis
    m "I can't believe this shit. Your precious little fuckrag is missing and you're just going to sit there."
    m "Well I'm going after [mc]. With or without you."
    m "If you come along? He might actually {i}listen{/i} to you."
    m "I can {i}find{/i} him, but {i}you're{/i} the one who has to bring him home."
    m "Cos' if it's just me? Hell, maybe I'll settle for putting a bullet in his skull. How's that sound?"
    show loken roll at jolt
    l "...You are more like [mc] than you believe."
    m "Then why won't you come with me?"
    show loken scowlm with dis
    l "Because you are too much like him."
    show loken scowl with dis
    m "Loken, he {i}needs{/i} you."
    show loken wat with dis
    l "You choose to re-appear after many years and tell me I should go on this journey. You tell me I should trust you, after all you have done."
    m "Yeah, I get it. I'm a murderous piece of shit. Bla bla. But I'll find him. You know I will."
    m "It's worth a shot, isn't it? Even if you trust in his judgement, you at least want to know that he's still alive, yeah?"
    show loken nm with dis
    l "Tell me where you will begin."
    show loken n with dis
    m "The house of blood and marble."
    show loken wat with dis
    l "You believe he will be there?"
    m "No, but that's where I'll pick up his trail."
    show loken scowl with dis
    l "Explain."
    m "I can't."
    show loken roll at jolt
    l "Yes, you can. Explain."
    show loken n with dis
    m "Ngh... [mc] and I were-... we were working on something there, alright? A big project."
    show loken wat with dis
    l "Tell me what this project is."
    m "If I say, you won't come. You need to see it for yourself."
    show loken nm with dis
    l "Hm. You have been to the house since he left?"
    show loken n with dis
    m "No. Last time I was there, [mc] was still around. I refused to go back. Until now."
    show loken wat with dis
    "Loken pauses. I can see the brain cogs whirring behind his eyes. He's {i}thinking{/i}. Always dangerous where he's concerned."
    show loken nm with dis
    l "I will ask you a question."
    show loken n with dis
    m "About seven inches."
    show loken roll at jolt
    l "That is not the question."
    show loken nm with dis
    l "[mc] has been gone for five years. You have spent this time destroying Ashlander gangs. You have made many enemies. You have done this in pursuit of relief for your pain."
    show loken n with dis
    m "Eat my ass, fuck-puppy. Ashlanders were out of control, and I decided to do something-"
    show loken scowl with dis
    l "You disgrace your training by lying to yourself."
    m "Gods, you're deluded. Sorry if you thought I was a 'good person' underneath it all."
    show loken scowlm with dis
    l "Enough. This is my question. You have chosen to find [mc] after all this time. You could have done this at any point, but you have chosen now."
    show loken scowl with dis
    l "Explain."
    m "Drevonia isn't giving me much of a choice."
    show loken scowlm with dis
    l "Drevonia holds no sway over you. She would not risk your execution. [mc]'s wrath would be her end. She knows this."
    show loken scowl with dis
    l "So tell me why {b}you{/b} have chosen to pursue him."
    m "...No."
    show loken wat with dis
    l "Mm."
    "He stares, unblinking, for the longest amount of time, quietly judging like a bored cat that thinks it's better than you."
    show loken nm with dis
    l "I will go with you to the house of blood and marble."
    show loken n with dis
    m "And after that?"
    show loken scowlm with dis
    l "We will see. Wait for me outside. I will prepare."
    show loken n with dis
    "Success! I'll take whatever I can get."
    m "Don't be long."
    hide loken with dis
    "I offer a mock salute, then backstep outside before he can shoot me another of his charming glares."
    play sound "audio/ldoor1.ogg"
    play background "audio/outdoor_atmos.ogg"
    scene bglodgeext with swipe
    show ed nm at centere2 with moveinleft
    e "So? Any luck?"
    show ed n with dis
    m "He's with us."
    show ed smile at jolt
    e "Wow, you actually did it!"
    m "You doubt my powers?"
    show ed wat with dis
    e "I doubt your {i}personality{/i}, mate."
    play sound "audio/ldoor2.ogg"
    hide ed with dis
    "After a few moments of twiddling our thumbs, Loken emerges."
    show ed smile at righte1
    show loken n at leftl1
    with moveinleft
    e "Loken! Hey!"
    show loken wat at jolt
    l "Mhm. You are also here. Good."
    show ed blush with dis
    e "Uh, yeah. You remember me, right?"
    show loken nm with dis
    l "Mhm. Otter."
    show ed blush2
    show loken n
    with dis
    e "Uhm. It's Ed."
    show loken scowl with dis
    l "No. {i}Edias.{/i}"
    m "Damn, son, you just got full-named."
    show ed blush with dis
    e "O- oh, no, no. Just Ed is fine."
    show loken scowlm with dis
    l "No. You are called Edias."
    show ed blush2
    show loken scowl
    with dis
    e "Yeah, but everyone calls me-... y'know, mate, Edias is fine."
    show loken n with dis
    l "Mhm. Good."
    show ed nm with dis
    e "Did Mylo fill you in?"
    show ed wat with dis
    m "He wishes."
    show ed roll at jolt
    show loken nm with dis
    l "I will follow you into the Hushed Lands. Mylo claims he can find [mc]'s trail."
    show ed nm
    show loken n
    with dis
    e "Alright. Might be a few days travel. You got everything you need?"
    show ed n
    show loken nm
    with dis
    l "I do not need supplies. I will live on the land. You must also learn to do this, Edias."
    show loken wat
    show ed wat
    with dis
    m "See? Even {i}he{/i} thinks your fancy soaps are a waste of space."
    show ed blush2 with dis
    e "Eheh. Right. Right. Soooo, we're good to go? What's the plan?"
    show loken n
    show ed n
    with dis
    m "We cross the Spine and get into the Hushed Lands by the end of the day. Then we head east. It's a couple of days travel to the house of blood and marble."
    show ed wat at jolt
    e "The house of {i}what{/i} now?"
    m "Blood and marble. Don't look at me, [mc] names it. He loves being theatrical and weird."
    show loken nm with dis
    l "Mylo and [mc] turned this place into a hideout many years ago. It is where they planned their expeditions and rested."
    show ed nm
    show loken n
    with dis
    e "That's where we'll find [mc]?"
    show ed n with dis
    m "We'll find his trail. I've got some gear stashed I can pick up."
    m "And, most importantly, there's something there we need if we're going to find him."
    show loken wat
    show ed smile
    with dis
    e "Ohhh. What is it?"
    m "It was our biggest project. I can't tell you now."
    show ed roll at jolt
    e "Ugh. Mate, just tell us what we're looking for."
    show ed angry with dis
    m "You'll freak out. Better to just see it in person."
    show ed scowl with dis
    e "Ugh... I don't like your surprises. They're not fun. I usually end up covered in blood."
    show ed grin at jolt
    e "But hey, this job is gonna' be great! You, me, Loken, all travelling together! Off to rescue a lost witch!"
    show loken nm with dis
    l "I will not travel with you."
    show ed wat at jolt
    show loken n with dis
    e "Wha?"
    show loken nm with dis
    l "You and Mylo will travel together, and I will follow. I will be unseen. You will not notice me unless I am needed, or we are resting for the night."
    show ed nm
    show loken n
    with dis
    e "Ohh... uhm. Sure. That works?"
    show ed wat with dis
    m "Blackrunner behaviour. Just go with it. He knows what he's doing."
    show loken nm with dis
    l "Do not concern yourself, Edias. I will always be watching."
    show ed blush2
    show loken n
    with dis
    e "I'm still a {i}little{/i} concerned."
    show loken nm with dis
    l "Mylo. You are knowing the route through the Spine?"
    show ed n
    show loken n
    with dis
    m "Ed and I have done it a few times."
    show loken n with dis
    l "Good. Then begin. I will follow shortly."
    "I gesture for Ed to walk with me."
    m "Let's hustle. I want to get out of the Spine before night. Don't fancy letting my nuts go crusty and cold in those mountains."
    hide loken
    hide ed
    with dis
    "Ed follows me with a perturbed glance back at Loken, who simply watches us leave without so much as a blink."
    show ed wat at centere2 with dis
    e "So, uh... is he just going to follow us later?"
    m "It's Loken's thing. He likes to move without being seen. Don't worry, he can keep up."
    show ed blush2 with dis
    e "That's a little weird."
    m "Works for me. You really want him walking next to you, suffocating us with his dumb-of-ass brain-dead small talk?"
    show ed sad with dis
    e "But Loken was always nice to me when we were kids. I like him."
    show ed blush with dis
    m "Gods, resist the urge to present him your hole, will you?"
    show ed shout at jolt
    e "Shut up!"
    show ed blush2 with dis
    m "Loken is stubborn as two rocks trying to fuck. I don't like him."
    show ed wat with dis
    e "Then why'd you ask him to come along?"
    m "[mc] won't listen to me. I'll do the finding; he does the talking."
    show ed roll at jolt
    e "Right. So you can avoid facing [mc] even longer."
    show ed wat with dis
    m "Not even. Loken's a bargaining chip. He's the only weakness [mc] has."
    show ed shock with dis
    e "And Loken's just-... {i}fine{/i} with that?"
    m "I said what I needed to say."
    show ed blush2 with dis
    "Ed grumbles, looking back at Loken with concern."
    show ed sad with dis
    e "I dunno' if he's the kind of guy we should be manipulating, mate."
    m "What's wrong with a little manipulation? I give myself a thorough manipulation every now and then."
    show ed angry at jolt
    e "Ahh, just like you manipulated {i}me{/i} into coming along?"
    m "Hey now! I didn't {i}manipulate{/i} you! I {i}asked{/i}. There's a difference. You're the only person in this world I actually trust. Everyone else? I'll say whatever I need to get the job done."
    show ed smile at jolt
    e "Don't say that. I'm sure there are other people you like."
    m "...I like your tits."
    show ed angry at jolt
    e "My tits aren't sentient beings, you numpty."
    m "If your tits {i}could{/i} talk, what would they say?"
    show ed roll at jolt
    e "Mate, {i}really?{/i} Let's talk about your repressed emotional trauma instead."
    show ed n with dis
    m "Pfft. Well played."
    hide ed with dis
    "It's like a scene from a children's story. Two best friends, out for vengeance and inflamed with sexual lust, on a quest to find the meanest, maddest wizard there ever once was."
    "And Loken's there too, I guess."
    scene bgblack with dis5
    "...This is really happening, isn't it?"
    "Fuck. Just-... keep going. It'll work out. Somehow."
    stop background fadeout 3
    play background2 "audio/spine_wind.ogg" fadein 3
    scene bgspine1 with dis_m
    pause 2
    "Half a day later, and here we are. The Spine."
    "Illayla is safe by comparison. It's well mapped, cushioned by powerful clans and easy to travel. A tiny pocket of civilisation, with a touch of murder and backstabbing as spice on the side."
    "If that's not your cup of tea, you've got two ways out. For one, you could travel through the Blackzones: the best option if you have a crippling fear of life and sanity."
    "But if you'd rather not die horribly, the only way out is the Spine. It's a passage of ravenous mountains that reach high enough to pierce the clouds. Dangerous, but free of Blackzones."
    "Stray too far from the known paths and gravity will have a few stern words with you. The mountains are sprinkled with splattered corpses who lost their footing and burst like boils on the rocks below."
    "It's a deadly route. The slightest throb of complacency and you're done."
    scene bgspine2 with swipe
    "Stone crunches beneath my feet. I hoist myself up onto a crag of jagged stone, the cold wind shearing through my fur. Ed holds his hand out for me to grab, tugging me up the last few feet."
    show ed n at centere2 with moveinleft
    m "Knew I should've stretched..."
    show ed nm with dis
    e "Wanna' take a break? We could do my stretch routine. It really frees up the joints."
    show ed n with dis
    m "Or we could fuck? Same difference."
    show ed roll with dis
    e "What, up here? Too cold, chap."
    show ed n with dis
    m "There go my hopes of crawling down this mountain with a shattered pelvis and a smile."
    show ed smile at jolt
    e "Hey now. I'd be gentle on you."
    show ed wat with dis
    m "Where's the fun in that? Taking a facial from you must be like having a fist full of gravel thrown in your face."
    show ed grin with dis
    e "Want me to punch you on the jaw? You can pretend it's my jizz and get off on it."
    show ed n with dis
    m "You have the {i}best{/i} ideas."
    "He claps my shoulder, turning us towards the path ahead."
    show ed smile with dis
    e "Whoa. I've never seen the Spine so clear."
    m "A little bit of cloud cover wouldn't hurt."
    show ed grin at jolt
    e "Are you kidding? I love the view! It's gorgeous!"
    show ed wat with dis
    m "Gorgeous how? They're mountains. Behind them are more mountains. And between those mountains sit further mountains. This whole world is nothing but mountains. Seen one, seen them all."
    show ed nm with dis
    e "Yeah but these are special mountains."
    show ed wat with dis
    m "I suppose all the rotting corpses add artistic value. Imagine knowing your dead body will rot on a cliffside while starving coyotes munch on whatever's left of you."
    show ed angry with dis
    e "You have to ruin everything, don't you?"
    show ed n with dis
    "We stand side by side, taking in the view. So many people live and die trapped in Illayla. They never see this side of the world – even though it's right on their doorstep."
    show ed nm with dis
    e "We're making good time. We could rest at Crowham for the night at this rate. It'd be nice to have a roof over our heads."
    show ed wat with dis
    m "We can't go to Crowham."
    show ed wat at jolt
    e "Why not?"
    m "We {i}can't.{/i}"
    show ed angry with dis
    e "...Who did you piss off there?"
    m "What?! No one! How dare you accuse!"
    show ed angry at jolt
    "..."
    m "Alright, fine, I told the overseer I only have two weeks to live. Three years ago."
    show ed roll at jolt
    m "Don't give me that look. It worked. I fucked her."
    show ed angry with dis
    e "Is there anyone in the Hushed Lands who {i}doesn't{/i} hate your guts?"
    m "Best we avoid people, for safety. People tend to hate me."
    show ed nm with dis
    e "You {i}are{/i} an asshole."
    show ed n with dis
    m "It's reactionary. The sooner you see Illayla for the magnificent disaster that it is, the better."
    show ed wat with dis
    e "Is this all because you hate Drevonia?"
    m "Yes. No. Maybe. Perhaps."
    show ed roll with dis
    e "Well that's comprehensive."
    show ed wat with dis
    m "You know why I trust you? You're not a brick under her thumb. Nobody else wants to be {i}anybody{/i}."
    show ed sad with dis
    m "Illayla has no soul. Nobody matters. Nothing changes. Even most Blackrunners don't give a fuck anymore. You can't save people who don't even want to save themselves."
    m "I can't take it anymore, Ed. I want people who {i}fight.{/i}"
    show ed n with dis
    m "Like {i}you{/i}. You get off your ass when there's shit to be done. When someone gets knocked down, you help them get back up. That's why I like you."
    show ed roll with dis
    e "...And my tits, too?"
    m "They {b}are{/b} spectacular."
    scene bgspine3 with swipe
    "I take a moment to study the path ahead. We're over halfway."
    show ed nm at centere2 with moveinleft
    e "When was the last time you did this trek?"
    show ed n with dis
    m "Last season. I was hunting leads."
    show ed shock with dis
    e "In the winter? You mad bastard."
    show ed n with dis
    m "I'm winter-born. It's in my blood."
    show ed nm with dis
    e "What kind of leads were you chasing?"
    show ed n with dis
    m "Ashlander stuff."
    show ed roll with dis
    e "Ahh, yeah. Your whole 'kill them all' crusade. What convinced you that was a good idea?"
    show ed n with dis
    m "You remember when the Draconi and Riptide clans merged?"
    show ed sad with dis
    e "Yeah, it was bloody shitshow. Ashlander gangs grew out of control. Every other job we got was kicking some warlord's teeth in."
    show ed nm with dis
    e "But it settled down in the end. So why go after them? Things were improving."
    show ed n with dis
    m "{i}Because{/i} things were improving."
    show ed angry at jolt
    e "Mate, stop being mysterious. Just tell me."
    m "After [mc] killed Kaius, Ashlander activity doubles, triples, quadruples. Daylight robberies, murders, smuggling runs – it all gets out of control."
    show ed wat with dis
    m "Then, out of nowhere, it {i}stops.{/i} Kinda' mysterious, don't you think?"
    m "I knew something didn't add up. I did some digging, and I was right."
    show ed nm with dis
    e "So what caused the gangs to back down?"
    show ed n with dis
    m "Take a guess."
    show ed wat with dis
    e "Uhh-... Blackzone stuff? New brand of Demon, maybe?"
    m "Nope."
    show ed wat at jolt
    e "Was [mc] behind it?"
    m "Ohh, good guess! {w}Wrong, though."
    show ed roll at jolt
    e "I give up. Tell me."
    show ed n with dis
    m "Someone took control of the gangs."
    show ed shock at jolt
    e "What, of {b}all{/b} of them?!"
    show ed wat with dis
    m "Exactly. One warlord pulling the strings on nearly every Ashlander gang out there. No one ever sees him. No one knows he exists."
    m "He's not a man. He's a spider. Sits in a web of connections and shadows, pulling every thread like it's poetry."
    m "If he wanted, he could bring them together and take over Illayla in a month. He's got every one of us clamped around the balls and nobody has a clue."
    show ed shock with dis
    e "How could one person do that?"
    show ed n with dis
    m "He has chosen people planted in every gang. Sylas was one of them. They keep pressure on the warlords. He lets them do their own thing, but as soon as they step out of line? They get taken out and replaced."
    show ed angry with dis
    e "And you put yourself on this guy's shit list. Nicely done, you muppet. Did you at least get close to him?"
    m "No. Best I got was a name. Malphas."
    show ed wat with dis
    e "So who is he?"
    m "Absolutely no idea."
    m "Just-... after [mc] fucked me over, I guess I had a lot of hate to work out. And if Malphas loses a bit of control? Everyone wins."
    show ed sad with dis
    e "...What really happened, chap?"
    show ed n with dis
    m "Pfft."
    show ed sad at jolt
    e "You're hurt, and I need-... {b}want{/b} to help!"
    m "Ed, it's not-"
    show ed scowl at jolt
    e "Don't be all 'not my problem'. It's making me nervous."
    show ed wat with dis
    m "If you're gonna' keep asking, you might as well turn back."
    show ed scowl at jolt
    e "Oh yeah? Maybe I will!"
    m "What?! No, I was {i}kidding!{/i} Don't go back now, I need-... {b}can't{/b} do this without you!"
    show ed angry with dis
    e "Fine. But you'll have to talk to me eventually."
    show ed sad with dis
    "Annoyed, Ed turns around and furiously scans the path we just walked, neck craning to the horizon."
    show ed n with dis
    m "Don't bother. You won't see him."
    show ed wat with dis
    e "What if he's fallen behind?"
    m "That's what Loken {i}wants{/i} you to think. You're walking innocently through the Blackzone, your pretty ass all vulnerable and edible-"
    show ed angry with dis
    e "Leave my ass out of it."
    show ed n with dis
    m "-you hear a noise behind you. You turn! Nothing there..."
    m "Must've been the wind, you think. So you turn back around and {b}bam!{/b} Loken's already got his knot halfway down your throat!"
    show ed wat with dis
    e "I get it, Mylo. He's sneaky."
    m "And he's got a nose like a bloodhound. He won't lose us. Blackrunners are {i}crazy{/i} good trackers."
    show ed wat at jolt
    e "{b}You're{/b} a Blackrunner."
    m "[mc] taught me different. He wasn't one for the whole sneaky predator thing, either. Preferred to rip your spine out and beat you to death with it."
    show ed angry with dis
    e "That doesn't seem physically possible."
    show ed nm with dis
    e "Also, not being sneaky doesn't make you {b}not{/b} a Blackrunner."
    show ed wat with dis
    m "Of course not. It's everything else I do that disqualifies me."
    scene bgspine4 with swipe
    "As we start descending from a particularly obnoxious peak, Ed falters."
    show ed blush2 at centere2 with dis
    m "What's wrong?"
    show ed blush2 at jolt
    "He whines, grinding his jaw and looking around anxiously."
    m "What? You popped a boner? Relax. It's a perfectly natural boy thing-"
    show ed shout at jolt
    e "{b}No!{/b}" with hpunch
    show ed blush2 with dis
    e "I need to pee."
    m "...So pee."
    show ed blush2 at jolt
    e "I can't!"
    m "Because you're hard?"
    show ed shout at jolt
    e "I'm not hard!" with hpunch
    show ed scowl with dis
    m "I need proof."
    show ed blush2 with dis
    e "I can't pee around people."
    m "{i}Still?!{/i}"
    show ed shout at jolt
    e "I get nervous!"
    show ed blush2 with dis
    m "Why? It's just me. And I'd piss on your face if you asked nicely."
    show ed blush2 at jolt
    e "You're gross. I'll... be right back."
    hide ed with moveoutright
    "I roll my eyes as Ed saunters off."
    m "You sure it's just a piss? These mountains have been through enough without being defaced by one of your monster shits."
    e "{b}Shut up!{/b} Don't go anywhere!" with hpunch
    m "I won't leave this spot."
    "Once Ed is out of sight, I immediately leave the spot in search of higher ground to scout the path ahead."
    scene bgspine5 with swipe
    "If I know Ed, he'll be a while. That otter has a bladder like a pufferfish."
    "Taking in the mountains ahead, I reckon the worst of the pass is behind us already."
    "The Spine has several safe paths you can take, but deciding which one to use is key. It's always a gamble, and it's entirely weather dependent. That's why wise travellers always check the condition of the sky first."
    "If it's wet? You take the eastern route. If it's windy? You take the central path through the caves. If it's foggy? Go with the sidewinding path. And if it's bright? Choose the lower route or get your retinas burnt out."
    "And, of course, if there's a storm you hunker down and finger yourself until it clears. No one travels the Spine when it's storm season unless they're violently allergic to being alive."
    "Seems simple enough, but then the weather decides to act really fucking cute halfway through and switch up conditions. You need to know how to change paths."
    "Suddenly, behind me, I hear it."
    "{i}Footstep. Too light for Ed. Too harsh for Loken.{/i}"
    "{i}Stranger. Approaching from behind. Waited until I was alone. Hostile.{/i}"
    "There's the shuffling of someone in heavy gear, then a pause before a loud clunk – a crossbow being primed to fire."
    st "Arms up. Hands where I can see. Turn around. {i}Slowly.{/i}"
    "I hate being right. {w}Ahh, who am I kidding, I love it."
    "With my most sarcastic of annoying sighs, I do what the nutter says. Hands up, shoulder height, and slowly turn to face my new best friend."
    show str n at centerd1 with moveinleft
    st "You move, I shoot. Clear?"
    m "Crystal."
    show str n:
        subpixel True
        xanchor 0.5
        yanchor 0.5
        xalign 0.45
        yalign 0.05
        zoom 1
    with dis
    "She edges closer to me, eyes locked to mine. I won't lie; my heart is hammering. Adrenaline starting to pump."
    "It's exciting. She wants to play. Game on, bitch."
    show str nm with dis
    st "You're smaller than I expected."
    show str n with dis
    m "Just wait 'til you see my cock."
    show str snarl with dis
    st "The child of smoke and flame... or are you nothing without the witch?"
    m "Never claimed to be a saint."
    show str n at jolt
    st "Those things at your waist - they're your kill-sticks? I've heard about them."
    m "They're called {i}pistols{/i}."
    show str nm with dis
    st "Make a move for them and I put a bolt between your eyes."
    show str n with dis
    m "Bitch, I can draw faster than you could pull that trigger."
    show str n at jolt
    st "Whatever. Where's your buddy?"
    m "Shitting. Or pissing. Hard to tell with him."
    show str snarl with dis
    st "That works fine. The bounty is just for you. He can go."
    show str n with dis
    "Bounty hunter? Noooo, no no... there's much more to this."
    play sound2 "audio/mv_start.ogg" noloop
    pause .6
    stop background2
    play background "audio/mylo_vision.ogg"
    show mylovision_f
    camera at mylo_vision
    show bgspine5:
        matrixcolor SaturationMatrix(0)
    show str n
    show crt_noise
    show mylovision at spin(30):
        subpixel True
        xalign 0.5
        yalign 0.5
        xanchor 0.5
        yanchor 0.5
    "{i}Posture's wrong. Trained, but improvising. Boots worn down on the outside - long-distance walker. Waited 'til I was alone. Knows about Ed. Not Loken. Sloppy. Emotional.{/i}"
    "{i}Three metal charms in her braid. Doesn't fit her style. Callouses on her fingers. Wound on her temple. Jagged. Recent. Shrapnel. Fur scorched in patches around it. Blast injury. Improvised explosive.{/i}"
    "{i}Decent crossbow. Knows her stuff but doesn't hold it properly. Not trained. Knew my pistols, too. Most don't. Recognition. She's here for me. But hasn't shot yet. Guilt? Fear? No, bitterness: a paralytic. Lots to unpack.{/i}"
    "{i}Not professional. Personal.{/i}"
    play sound "audio/mv_end.ogg"
    pause .1
    play background2 "audio/spine_wind.ogg"
    show mylovision_f
    show bgspine5:
        matrixcolor SaturationMatrix(1)
    hide crt_noise
    hide mylovision
    camera
    stop background
    show str n
    m "You're tense."
    show str shock with dis
    st "...What?"
    m "It's in the shoulders – too stiff."
    show str snarl at jolt
    st "I can take you alive or dead, so stop talking."
    show str n with dis
    m "Eyes shot. Sleep deprivation. You haven't slept for-... what, three days? That lines up."
    show str shock at jolt
    st "Lines up...?"
    m "Came looking for some closure, did you? I dig it."
    show str snarl at jolt
    st "Haven't you ever been held up before? There's usually not this much {i}chat.{/i}"
    show str n with dis
    m "You're not a bounty hunter. This is personal."
    show str n with dis
    st "You don't know a thing about me, cat."
    m "I know you were a weapons trader from Riptide before it collapsed and that you have three sisters with the Draconi who've cut ties with you, possibly because they didn't approve of your loyalty to Kaius."
    show str shock at jolt
    "..."
    show str snarl at jolt
    st "How-... how the hell did you know-"
    m "I didn't {i}know.{/i} I {i}noticed.{/i} Your stance screams military drill without polish. Feet square, arms tense. Kaius' signature stance. Only he taught it."
    show str n with dis
    m "The crossbow. Decent make. You know your stuff, but nobody trained you to hold it properly. Callouses on your fingers - they're from fletching. Seen them a hundred times. You made weapons. Sold them. Didn't really {i}use{/i} them."
    m "You were in his army. Non-combat role. But Riptide collapsed years back, and still you haven't dropped that stance. You're still loyal. One of his leftovers."
    show str shock at jolt
    st "But-..."
    m "Three sisters? Bit of a guess, good one though. Your three charms. Each has a different symbol. Not your style. So, gifts. Children? Not likely for a gang member. Parents? Nope, you'd only have two. Siblings, then. One for each."
    m "You were thrown to the wilds when Riptide collapsed but you won't go to your sisters for help. That says you're estranged. Easy - they sided with Drevonia, but you loved Kaius too much for that."
    m "You chose Kaius over your own flesh and blood? That's low even for me."
    show str shock at jolt
    st "You son of a-"
    show str n with dis
    m "But why are you here? Ahh, Sylas. You're here four days after he was shot, looking for me. You waited 'til I was alone to move in, so it's just me you want."
    m "And your head wound. Shrapnel damage. Black powder. My signature."
    show str n at jolt
    "I grin. It usually irritates them more if I grin."
    m "Did I get anything wrong?"
    "She stares at me, half bewildered, half enraged. She brandishes the crossbow with a growl. I raise my hands higher, mock-innocent."
    show str n at jolt
    st "Two sisters. One brother."
    m "Eh. Balance of probability."
    m "So. You were there. I don't remember leaving survivors. Were you in the patrol or were you one of the screamers?"
    show str nm with dis
    st "You're a piece of shit."
    show str n with dis
    m "Ah. Perimeter guard. No offence, but you sucked at your job."
    show str snarl at jolt
    st "You killed {b}everyone{/b} there!"
    show str n with dis
    m "Uh. Evidently {i}not?{/i}"
    show str nm with dis
    st "Why?! What did we do to you?!"
    show str n with dis
    m "I needed Sylas. Do you really want to die avenging {i}him?{/i} You know he exclusively fucked the elderly, right?"
    show str nm with dis
    st "You wiped out my entire clan... just for Sylas?!"
    show str n with dis
    m "It was quicker than negotiating."
    show str shock at jolt
    e "{b}Hey!{/b}" with hpunch
    hide str with dis
    "Ed barrels in like a bull in heat, fists shaking and eyes wide with alarm. She sidesteps with a snarl, putting us both in her line of sight, her crossbow never leaving me."
    show str n at strr
    show ed shock at edl
    with moveinleft
    e "Mate, what the hell?!"
    m "Easy, Ed. Just having a nice chat."
    show ed scowl at jolt
    e "Look, whoever you are-"
    show str snarl
    show ed shock
    st "{b}Shut up, otter!{/b} This ain't about you!" with hpunch
    show ed wat
    show str n
    with dis
    st "Just deciding whether or not I should kill your friend {i}slowly{/i}..."
    m "Mmmmno. You're not smug enough for that."
    show str nm with dis
    st "You don't know me. Not really."
    show str n with dis
    st "But I know {i}you{/i}. Everyone knows {i}you{/i}. The Blackrunner who turned."
    show str snarl at jolt
    st "Sylas was-... he took me in when I had nothing."
    show str n with dis
    m "And now you're {i}back{/i} to nothing. That's why you're butthurt about it. Too fucked up to admit that Kaius was an asshole and go back to your siblings. Nah, you'd rather murder me instead."
    show ed scowl with dis
    e "This isn't gonna' end well for you, lady. If he dies, so do you."
    show str snarl with dis
    st "He shows up that night. Came out of nowhere. Blew us all to hell and just-... left?!"
    show str n with dis
    st "No. No, no. You don't get to walk away this time."
    show ed wat with dis
    m "Sylas had something I wanted. You were collateral. Deal with it. Or find another warlord's dick to suck. I'm sure there's a few left I haven't yet cut off."
    "She glares at me, caught between nailing my heart with a bolt and Ed's imposing figure. With a flash of yellowing teeth, she brandishes her crossbow and takes a step forward."
    st "It's so easy for you, isn't it? You don't deserve to keep breathing, {w}{b}kitten.{/b}"
    show image "images/fx/red.webp" onlayer front:
        alpha 0
        linear .1 alpha 1
        linear .3 alpha 0
    show bgspine5 at red_horror
    show str n at strr
    show ed wat at edl
    with dis
    play sound "audio/boom2.ogg"
    camera at weak_pant_idle(bob=9, pant=2.5, base_zoom=1.07)
    pause 0.5
    play sound2 "audio/drone1.ogg" fadein 4
    play sound3 "audio/heartbeat1.ogg" fadein 4
    show expression "images/fx/pain.webp" as pain onlayer front:
        alpha .6
        linear .5 alpha .4
        linear .5 alpha .6
        repeat
    with dis_m
    camera at weak_pant_idle(bob=9, pant=2.5, base_zoom=1.07)
    "I {i}freeze.{/i}"
    "Deep, paralysing fury. It seizes me suddenly, unyielding, like a red-hot brand slammed into my soul."
    hide ed
    show str n at centerd2
    with dis
    m "{size=17}What did you call me...?{/size}"
    show str n at jolt
    "She blinks, unmoving."
    st ".{w=.3}.{w=.3}.{w=1}{i}Kitten.{/i}"
    "I twitch. Ed clocks it straight away."
    e "Uh, lady? I wouldn't call him that. He {b}really{/b} doesn't like it."
    "I've got nothing. No witty snapback. No jokes. No insults."
    "{i}Kitten.{/i}"
    "It's ancient history. A dagger. Raw, unforgiving and absolute."
    show str nm with dis
    st "{size=18}Heh... the child of smoke and flame has a weakness.{/size}"
    show str n with dis
    "..."
    show str n at jolt
    st "Run out of jokes, {i}kitten?{/i}"
    m "Say it again and you're dead."
    hide str
    show str n at strr
    show ed blush at edl
    with dis
    e "Mylo? Keep it cool, chap, okay?"
    show ed scowl at jolt
    e "Lady, we don't wanna' hurt you. You don't really wanna' hurt us, do you?"
    show ed roll at jolt
    e "I mean, okay, you probably wanna' hurt {i}him{/i}. But trust me, he's like that to everyone."
    show ed wat
    show str snarl
    with dis
    st "Do you even {b}know{/b}, otter?! Do you know the things he's {b}done?!{/b}"
    show ed blush2
    show str n
    with dis
    e "If I'm honest, I probably helped him do most of it..."
    show ed blush
    show str nm
    with dis
    st "No. You've got no idea, have you?"
    show str snarl at jolt
    st "I woke up to it. Screaming. Flames. People burning in their tents. Pieces of them scattered about."
    show str nm with dis
    st "Explosions that make your ears bleed... flesh and fur melted together. People {i}begging{/i} the pain to stop, crying for their mothers."
    show ed sad
    show str n
    with dis
    e "Y-... yeah, I get it. He's-... thorough."
    show ed angry at jolt
    e "But I promise you this - he won't kill you if you don't give him a reason. He isn't like that."
    show ed nm with dis
    e "We're leaving Illayla, okay? You won't see him again. Whatever he did to you, it isn't worth dying over."
    show ed angry with dis
    e "So put the bloody crossbow down. You can start over-"
    hide ed
    hide str
    show ed wat at edl
    show str snarl at centerd2
    with dis
    st "Start over with {b}what?!{/b} I lost everything! {b}Again!{/b} Why should I be the better person?! Why should the {b}kitten{/b} walk free?!" with hpunch
    play sound "audio/mylo_shot6.ogg"
    pause .25
    scene bgspine5
    stop background
    stop sound2
    stop sound3
    hide image "images/fx/red.webp" onlayer front
    hide pain onlayer front
    show ed shock at edl
    show str dead at centerd2
    show image "images/fx/gunshot_blood1.png":
        xpos .35
        ypos -0.1
        rotate 100
        alpha 1
        linear .6 alpha 0
    camera
    pause 2
    show str at fall_down(speed=1)
    pause 0.1
    play sound "audio/ed_hug.ogg"
    pause .2
    show bgspine5 with hpunch
    pause 2
    "I breathe out, slowly. The red haze of fury sinks back down. It's over. Buried, hidden and ignored once again."
    "{i}Try saying it now, bitch.{/i}"
    show ed sad with dis
    e "Ugh. Damnit, mate... I was trying to-"
    m "-save her. I know."
    "Ed's too sensible to judge me. Too wise. Honestly, I prefer pretending that {i}I'm{/i} the smart one."
    window hide
    show image "images/cgs/stranger_death.png" as death with dis_m
    if not renpy.seen_image("img1"):
        show img1
        hide img1
    pause 1
    window auto
    "There's a shuffling of heavy footsteps behind us. A soft crackling of bare feet on gravel and a light rustling of tattered clothes."
    l "Hm."
    "He bends down to the body."
    m "And where the hell were you?"
    l "Observing."
    "Ed might be too sensitive to berate me, but {i}he{/i} isn't. And he can do it with a single look. The tiniest spark of disappointment in his eyes."
    l "We will bury her."
    m "Feel free."
    hide death
    show ed blush at lefte1
    show loken scowl at rightl1
    with dis
    m "Ed and I are carrying on. Don't lose track."
    show ed sad with dis
    e "Yeah. Yeah, sure thing."
    show loken scowlm at jolt
    l "Mylo-"
    show loken scowl with dis
    m "Talk to the butt, fuck-puppy."
    show loken roll at jolt
    l "Hm. Fine."
    show loken wat with dis
    "He blinks a few times."
    show loken scowlm with dis
    l "Next time you intend to kill, do not play games with your victim."
    show loken scowl with dis
    m "Where's the fun in that?"
    m "C'mon, Ed. Let's move."
    hide loken
    hide ed
    with dis
    "I holster my pistol, crack my neck and turn around."
    "I don't look back to catch whatever silent communication passes between Ed and Loken."
    scene bgspine6 with swipe
    "Whatever they shared was fleeting – Ed quickly catches up to me."
    show ed sad at centere2 with moveinright
    e "You good?"
    m "Yeah. I'm fine."
    show ed wat with dis
    m "I {i}did{/i} warn her."
    show ed sad with dis
    e "Yeah, mate. Can't argue with that. I tried to save her."
    show ed n with dis
    m "That's what you do. Save lives. Especially mine."
    show ed grin at jolt
    e "Ha. Where would you be without me?"
    show ed n with dis
    m "Balls deep in crazy."
    show ed sad with dis
    "..."
    show ed wat with dis
    m "We've got a lot of ground to cover to clear the Spine. Unless you know a good spot for shelter?"
    show ed nm with dis
    e "In these mountains? Nope, sorry. We better hustle."
    show ed n with dis
    "..."
    show ed sad with dis
    e "I, uhm... I feel like-... ugh, man, you're really shutting me out."
    m "Ed-"
    show ed nm with dis
    e "Just-... I know you don't wanna' talk. But-... {w}I also know why you hate that name, and-"
    show ed shock at jolt
    "I spin around, fists clenched."
    m "Just shut up. {b}Shut. Up.{/b}"
    m "We don't talk about it. {b}Ever.{/b}"
    show ed sad with dis
    "..."
    show ed sad at jolt
    e "Please let me help, mate."
    m "Not with that."
    m "Ed. I need-... I need you to, uhm..."
    show ed nm with dis
    e "You {i}need{/i} me. That's all."
    show ed n with dis
    m "Pfft."
    show ed nm with dis
    e "I guess I can keep pretending I don't know for a little longer."
    show ed n with dis
    "I nod. Slowly."
    m "For what it's worth, you {b}are{/b} helping. You're {b}here{/b}. That's all I need."
    show ed roll with dis
    e "Sure. But it's not just about you, mate."
    show ed n with dis
    m "I-... yeah."
    show ed sad with dis
    e "You're all I've got, Mylo. When you're gone, I'm nothing. All I do is exist."
    show ed sad at jolt
    e "And you shutting me out feels like-... I dunno'. Like you're still gone. And I'm still alone."
    show ed nm with dis
    e "When you're messed up, I'm messed up. Imagine if it was the other way around."
    show ed n with dis
    m "True. I'd pin your nuts to your hole if I thought you were holding out on me. You're the more patient one."
    show ed sad with dis
    m "But I just gotta' focus on the job right now, alright?"
    show ed sad at jolt
    e "Yeah. I'll drop it. For now."
    show ed n with dis
    "..."
    show ed nm with dis
    e "Do you feel bad?"
    show ed n with dis
    m "About...?"
    show ed nm with dis
    e "Killing her."
    show ed n with dis
    m "Oh. Uh. Sure. A bit. Didn't have to go that way."
    show ed nm with dis
    e "She would've backed off. Probably."
    show ed n with dis
    m "Don't be sure. She's not the first to come after me. Revenge makes people stubborn."
    m "I've killed so many people at this point I just try not to think about it. It gets easier."
    show ed sad with dis
    e "You're just saying that. I can still tell when something's weighing you down."
    show ed n with dis
    m "Wanna' feel my nutsack on your tongue instead?"
    show ed roll at jolt
    e "Pfft. Deflecting."
    show ed nm with dis
    e "Well, it never gets easier for me. I still remember my first."
    show ed n with dis
    m "How I could I forget {i}that?{/i} It was brutal. You even scared me."
    show ed grin at jolt
    e "You're a fuckin' disaster, mate."
    show ed n with dis
    "He gives my dreadlocks a ruffle, leaving me to irritably rearrange them."
    m "Pfft. Yeah, well. For what it's worth, you're the only thing that's keeping me going."
    show ed wat with dis
    m "I don't-... function well without you."
    show ed roll at jolt
    e "No shit."
    show ed smile with dis
    e "C'mon. Let's move it, before anyone {i}else{/i} dies."
    hide ed with dis
    "Not much else is said. We focus on getting out of the Spine."
    "No more drama that day. No arguments. Just my own thoughts."
    "Dangerous company."
    window hide
    stop background2 fadeout 4
    play background "audio/she.ogg" fadein 4
    play sound "audio/whoosh.ogg"
    show bgwhite onlayer front:
        alpha 0
        linear 3 alpha 1
        linear 3 alpha 0
    pause 3
    show bgwhite2
    show dust1:
        alpha .3
    show dust2:
        alpha .3
    pause 6
    window auto
    sh "{size=20}Shh.{/size}"
    "{i}{w=.3}.{w=.3}.{w=.3}.{w=1}There you are. {w}Coiled on my throat.{/i}"
    "{i}It's exquisite. {w}Visceral oblivion. {w}Stitched into me.{/i}"
    "{i}Scratch my name into my eyes to remember what I am. {w}But it's you that sticks. {w}Boils me, oozing down my soul.{/i}"
    sh "{size=20}I've got you, kitten.{/size}"
    "{i}How many times have I ripped myself free? {w}It doesn't work. {w}Nothing does.{/i}"
    "{i}We always fuse back together. {w}It isn't love anymore.{/i}"
    "{i}I {b}can't{/b} kill you."
    "{i}{w=.3}.{w=.3}.{w=.3}.{w=1}Gods help me."
    stop background fadeout 3
    scene bgblack with dis_m
    pause 2
    play background "audio/campfire_outdoors.ogg"
    play background2 "audio/night_atmos.ogg"
    hide bgwhite onlayer front
    scene bgcampfire
    pause 2
    e "My turn!"
    show ed n at righte2
    show loken n at leftl2
    with dis
    m "This should be good."
    show ed smile at jolt
    e "Second kill."
    m "Second? Really?"
    show ed nm with dis
    e "Yeah! I know about your first kill, what about your second? Nobody ever asks about the {i}second{/i}."
    show loken wat
    show ed blush
    with dis
    l "You are certain this subject should be discussed?"
    show ed blush2 with dis
    e "Uhm. Well-... sometimes it helps to talk about things."
    show loken nm with dis
    l "Yes, but you must discuss these things with those you trust."
    show ed wat
    show loken n
    with dis
    e "We're a team, aren't we? You don't trust {i}us?{/i}"
    show loken nm with dis
    l "No."
    show ed sad
    show loken n
    with dis
    e "Aw..."
    m "Ha. Your crush rejected you."
    show ed blush
    show loken wat
    with dis
    l "Mm?"
    m "Ed wants his dirty otter tongue all over your cock."
    show ed shout at jolt
    e "{b}Mylo!{/b}" with hpunch
    show loken nm
    show ed scowl
    with dis
    l "Edias, I am loyal to [mc]."
    show loken wat at jolt
    show ed shout at jolt
    e "No! No, I don't have a-... {b}fuck!{/b} He's just winding you up!"
    show loken nm
    show ed blush2
    with dis
    l "Mm. Okay. Mylo often does this."
    show loken n with dis
    "Ed chews dejectedly on a piece of beef jerky. Loken continues switching between watching the campfire burn and checking our surroundings with a healthy dose of paranoia."
    "I have both pistols in my lap, running an oiled cloth over the cylinders. It's been a while since I've had a chance to clean the twins."
    "We're clear of the Spine. Loken found a good spot to rest for the night on the borders of the Hushed Lands."
    show loken wat
    show ed n
    with dis
    m "So, second kill stories. Are we counting double kills? My first was a two-fer."
    m "They got the jump on [mc]. Dozy fuck wasn't paying attention. I lobbed a shrapnel grenade. [mc] was {i}mad{/i}."
    show loken scowlm with dis
    l "It was reckless. You could have killed [mc]."
    show loken scowl with dis
    m "Give me a break. I was young and stupid."
    show loken roll at jolt
    l "You are still both of these things."
    show loken n
    show ed nm
    with dis
    e "My second was the crazy guy with the butcher's knife."
    show ed n with dis
    m "Ohh, the swine job. That one was brutal."
    show loken wat with dis
    l "Swine job?"
    show ed smile with dis
    e "Mylo and I give all the jobs we've done names. It's a tradition."
    show loken nm
    show ed n
    with dis
    l "I see. Explain this swine job to me."
    show ed nm
    show loken n
    with dis
    e "So there was this farmer, right? Was gonna' be exiled for smuggling Dawnsugar into his settlement. Claimed he was innocent. We figured he was honest."
    show loken nm
    show ed n
    with dis
    l "Tell me why you thought this."
    show loken n
    show ed blush2
    with dis
    e "Guilty people don't hire us."
    show ed n with dis
    m "They had rotating livestock. The Cooks were feeding plastic packets of Sugar to the pigs and selling the hidden doses. Couple days later, the pig shits it out and the user collects. Pretty smart."
    show loken nm with dis
    l "You were discovering this?"
    show loken n with dis
    m "It involved a rusty spoon and a pig autopsy that'd make your butthole pucker."
    show loken wat
    show ed blush
    with dis
    e "The Cooks marked the drugged swine with a brand. At night, the buyer sneaks into the farm, finds the right pig and, uh... {i}waits.{/i}"
    m "And the farmer is none the wiser."
    show ed nm with dis
    e "Mylo figured out the butcher was a buyer. He went nuts. Proper crazy. It was him or us. I chose him."
    show ed n with dis
    m "Punched the cunt so hard his jaw came loose. Wasn't much left of his skull."
    show ed n
    show loken nm
    with dis
    l "You are satisfied with this decision?"
    show ed sad
    show loken n
    with dis
    e "Not really. I don't {i}like{/i} hurting people. Or killing them. But I don't regret the ones I have."
    show ed n
    show loken nm
    with dis
    l "Mm. Good. It is an interesting story."
    show ed smile at jolt
    show loken n with dis
    e "What about you, Loken? What was your second kill?"
    show loken scowl at jolt
    l "No."
    show ed sad at jolt
    e "Aw."
    show loken scowlm with dis
    l "I do not speak easily of killing. I am a teacher. Only this, and nothing more."
    show loken n
    show ed nm
    with dis
    e "Oh... so, uhm, Mylo said you carry a Demon brain-thing around with you. Is that true?"
    show loken nm
    show ed n
    with dis
    l "Sometimes."
    show ed blush
    show loken n
    with dis
    e "D-... do you have it now? Where do you keep it?"
    show ed wat
    show loken scowlm
    with dis
    l "I do not have this with me now. It is dangerous to carry for long periods."
    show loken nm
    show ed n
    with dis
    l "I keep many pieces of the Demons I have encountered at my home. They are hidden. I use them to train my acolytes."
    show loken n
    show ed nm
    with dis
    e "Ah. Out of interest, why do people call you the Whisperer?"
    show loken nm
    show ed n
    with dis
    l "Many believe that I spoke with a Demon as a child in a place called Carmine."
    show loken n
    show ed wat
    with dis
    e "Did you?"
    show loken sad with dis
    l "No. I stumbled across the Demon's nest by mistake, but did not speak with it. I was saved by my mentor."
    show loken n
    show ed smile
    with dis
    e "Ohh, you mean Aya? I've heard all the stories about her. What was she like?"
    show ed blush with dis
    m "Gods, Ed, leave the dog alone."
    show ed blush2 at jolt
    e "Aw, c'mon. I'm just curious."
    show loken nm with dis
    l "Edias, I will ask you a question."
    show ed blush at jolt
    show loken n with dis
    e "O- oh! Okay?"
    show loken nm with dis
    l "You serve the Draconi as a smith, but tell me how you came to work with Mylo as a mercenary alongside this."
    show ed smile
    show loken n
    with dis
    e "Ohh, that. We were real good friends from the beginning. I used to think he was the smartest kid in the world when we were at school."
    m "True."
    show ed grin at jolt
    e "And I was the only one who didn't wanna' punch his face in."
    m "Also true."
    show ed nm with dis
    e "After Mylo left to train with [mc], I got picked up by a blacksmith. Turns out I'm a really good weaponsmith. It was nice finding something I could actually do, so I kept at it."
    show ed n
    show loken wat
    with dis
    l "But this did not fulfil you?"
    show ed blush2 with dis
    e "Uhm-... well, I mean, it {i}did{/i}. I'm never happier than when I smithing or helping someone. It's just-... after a few years, all that started to feel a bit-... {i}stale{/i}."
    show loken nm with dis
    l "Explain."
    show loken n
    show ed nm
    with dis
    e "I got this {i}thing{/i}. Probably hung around Mylo too much. I get-... well, bored. Like I'm wasting away."
    show ed n with dis
    m "You and me aren't meant for the ordinary life. That's why we got on so well."
    show ed sad with dis
    e "Yeah, mate. After a few years of it I started getting real low. Every day felt the same. I was like... is this how I'm gonna' spend the rest of my life?'. Felt like such a waste."
    show ed blush2 with dis
    e "So I, uhh... I started going to S'vae's contests."
    show loken scowlm with dis
    l "These were the fighting groups? They were dangerous events. The proper rules of duelling were not enforced."
    show loken scowl with dis
    m "Drevonia should've banned it well before that kid's skull got cracked open."
    show ed nm with dis
    e "Yeah. Yeah, they were brutal. But, {i}damn{/i}, every time it was my turn to fight it was-... it was awesome! I'd never felt more alive than when I was fist to fist with someone."
    show ed blush with dis
    m "Or getting your own ass handed to you. You were way too young to be messing around with that group."
    show ed blush2 with dis
    e "I know, I know. Every morning I was nursing a new bruise or a split lip at the smithy. But I was getting good. Took down some proper heavy hitters."
    show ed grin at jolt
    e "But then, guess who shows up after a few years? This prick!"
    "Ed clamps a hand on my shoulder and shakes me happily. I smirk."
    show ed n with dis
    m "[mc] decided I was ready to go it alone. I didn't feel like limiting myself to Blackrunner shit, so I had an idea – me and Ed, partners, selling ourselves out to whoever could afford us."
    show loken nm with dis
    l "Mhm. I am remembering the day you and [mc] returned. It was a good day."
    show loken n
    show ed nm
    with dis
    e "Sooo, what about you, Loken? What happened to you when [mc] vanished?"
    show loken nm
    show ed n
    with dis
    l "I keep to myself. I await his return."
    show loken n with dis
    show ed smile at jolt
    e "You should teach the kids at the Draconi again. We used to love it when you were in our classes."
    m "They were never {i}boring{/i}, I guess."
    show loken nm with dis
    l "There is no time for this. I run the Steps now."
    show ed wat
    show loken n
    with dis
    e "The Steps?"
    m "It's his Blackrunner academy thing."
    show loken nm with dis
    l "I have instructed the Chieftains of Illayla to send prospective acolytes to me. I assess them. If they possess the Four, they are invited to join the Steps."
    show loken n
    show ed wat at jolt
    e "How's that different from normal Blackrunner training?"
    show loken nm with dis
    l "A traditional Blackrunner will take only one acolyte. They will stay with this individual always, and travel with them."
    show loken scowlm with dis
    l "The Steps allow for me to train many acolytes. It is a series of progressive lessons and individual tasks. The learning is independent."
    show loken n
    show ed nm
    with dis
    e "How many Blackrunners are you training, then?"
    show loken nm
    show ed n
    with dis
    l "There are twelve."
    show ed shock at jolt
    show loken n with dis
    e "Twelve?! Bloody hell, is that even possible? Why so many?"
    show ed wat with dis
    m "When it turned out Demons can poke their noses out of Blackzones whenever they feel like it, [mc] figured that more Blackrunners were needed. Training them one at a time is too slow."
    show ed nm with dis
    e "[mc] teaches the Steps too?"
    show loken nm
    show ed n
    with dis
    l "He does not. He is busy with his own path, which is too dangerous for younglings to follow. But the Steps were his idea."
    show ed wat
    show loken n
    with dis
    e "What happens to the acolytes now, then? While you're not there?"
    show loken scowlm with dis
    l "They will present themselves to Drevonia in my absence. She will put them to work. They will learn what it is to help a clan."
    show loken n with dis
    m "Assuming she doesn't {i}eat{/i} any of them..."
    show loken scowl at jolt
    l "She would not do this."
    show loken n
    show ed n
    with dis
    "Loken draws in a deep breath, looking up at the night sky."
    show loken nm with dis
    l "The hour is late. You two must rest."
    show ed wat
    show loken wat
    with dis
    m "{size=17}Ngh, yeah, put me to bed, daddy.{/size}"
    show ed shout at jolt
    e "{b}Mylo!{/b}"
    show loken scowlm
    show ed roll
    with dis
    l "I will stand watch this night."
    show loken n
    show ed nm
    with dis
    e "I saw a little pond back in the clearing. I think I'll take a dip first."
    show ed n
    show loken wat at jolt
    "Loken and I both fix him with a {i}look{/i}."
    show ed shout at jolt
    e "{b}What?!{/b}"
    show ed scowl with dis
    m "Otter behaviour."
    show ed blush2 with dis
    e "C'mon, mate, if I don't get the pelt damp I start to stink!"
    m "I enjoy your natural aroma. It's like brimstone and sheath musk."
    show ed roll at jolt
    "Ed grumbles flippantly, before bending down to his pack and tugging out a bar of soap so disgustingly fragrant it makes me gag."
    show ed scowl with dis
    m "Couldn't resist bringing your prized bar of soap, could you?"
    show ed angry with dis
    e "Shut up."
    hide ed
    hide loken
    with dis
    "He storms off, his thick rudder-like tail bapping me in the face on the way."
    m "Whore."
    e "Asshole."
    "I love him."
    "With Ed gone, Loken and I are left in silence. I know better than to brave small talk with him."
    "The quiet between us is... long. And boring. I tap my foot. Impatient. And boring. Boring. Boringly boring."
    show loken n at centerl2 with dis
    m "I'm gonna' join him."
    show loken wat with dis
    l "Mm?"
    m "Gotta' clean the crust out my armpits. And I think there's mould growing under my tail. Right above the fuck-hole."
    show loken scowl at jolt
    "I stand, but Loken clamps a hand on my shoulder and pushes me back down on my ass."
    show loken scowlm with dis
    l "Sit."
    show loken scowl with dis
    m "Please don't."
    show loken scowl at jolt
    l "We will talk."
    m "No. I'm too young to lose the will to live."
    show loken nm with dis
    l "You will hear this. You will respond."
    show loken n with dis
    "Great. A 'dad' lecture from Loken. They're always one step below having your asshole picked clean by a flock of seagulls."
    show loken scowl at jolt
    l "You lost control of yourself today."
    m "Astute."
    show loken scowlm with dis
    l "A person is dead because of this."
    show loken scowl with dis
    m "And the world keeps turning. The rain keeps falling. The ass-mould keeps spreading. Good talk. Can I go?"
    show loken nm with dis
    l "But I do not wish to speak of the Ashlander you killed. We are speaking of {i}you{/i}."
    show loken n with dis
    "He points down at the pistols in my lap, freshly cleaned and seductively arranged."
    show loken nm with dis
    l "You created these weapons. Tell me of them."
    show loken n with dis
    m "Tell you what? Just point, pull the trigger, and boom. Handgun facial."
    show loken nm with dis
    l "Tell me of their creation."
    show loken n with dis
    m "Salvaged some of the parts when I was training with [mc]. Didn't take long to figure it out. Ed remade the parts that were too worn down."
    show loken scowlm with dis
    l "Mhm. These are ancient Zephyr weapons. You were saying the idea for these came to you in your dreams."
    show loken n with dis
    m "It was a Wit thing. Bit of a botch job, to be honest. The real things were probably better."
    m "Took a while to figure out how to make the bullets. Ed cracked it in a month or so."
    show loken nm with dis
    l "None have created these weapons before. It is extraordinary."
    show loken n with dis
    l "You have also brought extra Salvage supplies with you?"
    "I kick my pack, which sits snugly at my side."
    m "Bits and pieces. Some dynamite, electronic parts, sharp things. I usually work with whatever I find."
    show loken nm with dis
    l "Mhm. You use your Craft to defend yourself better than any other. You use your Wit to forge ancient, forgotten tools."
    show loken n with dis
    l "Your Guile has let you survive battles others would not. You would not have conquered Sylas' camp without it."
    m "It wasn't Guile. Just a simple equation: gun beats spear."
    show loken nm with dis
    l "Your Vigour lets you face the Blackzones without fear."
    show loken grin with dis
    l "As you would say, gun does not beat Demon."
    show loken n with dis
    m "Running away does. You'd know. You're the expert."
    show loken scowlm with dis
    l "My point is this: many have underestimated you. They are now dead. You are a talented Blackrunner, Mylo, though you will not accept this praise."
    show loken scowl with dis
    m "I'm not a Blackrunner anymore."
    show loken nm with dis
    l "This is not true. You only say this because you chose a path of chaos in your anguish."
    show loken n with dis
    m "Chaos has tighter holes."
    show loken nm with dis
    l "Tell me if this path you have walked for five years has eased your pain."
    show loken n with dis
    m "Of course not. Can I {b}go{/b} now?"
    show loken wat with dis
    l "Then you would choose this path again?"
    m "That's none of your buttwax, fuck-puppy."
    show loken nm with dis
    l "But now you have chosen to pursue [mc]."
    show loken n with dis
    m "It was on my 'to-do' list."
    show loken nm with dis
    l "Yes. But I am knowing why you have truly chosen to undertake this task."
    show loken wat with dis
    m "So I knock his fucking teeth out."
    show loken scowl with dis
    l "I do not think this will preserve your heart as you believe it will."
    m "I don't wanna' talk about it. I'm doing this because I can. Just like {i}you're{/i} doing it so you can get your dick wet again."
    show loken nm with dis
    l "I am not only here for [mc]. I am here to protect {i}you{/i}."
    show loken n with dis
    "His words hit my gag reflex like it's just been pierced by a Demon's luminescent bellend."
    show loken wat with dis
    m "Urk! The hell is wrong with you?! Why'd you have to say that?!"
    show loken wat at jolt
    l "Do not act like you are surprised to hear you are cared for."
    m "You fucked my birth-father, but I'm not gonna' start calling you daddy on the regular."
    show loken nm with dis
    l "No, but I am remembering the young tiger who learned well. He listened. He was a good person."
    show loken n with dis
    m "Can you even breathe with all the crap coming out your mouth?"
    show loken nm with dis
    l "You are still capable of good things. You know this in your heart."
    show loken n with dis
    m "I've been reliably informed that I don't have one."
    show loken wat with dis
    m "Let's get something straight - I need you to make [mc] come home. I {i}don't{/i} need you for anything else. I have Ed for the rest."
    show loken nm with dis
    l "Yes. Edias is good. You would not have brought him if you knew you did not need his support."
    show loken n with dis
    l "You are {i}trying{/i}. I see this."
    show loken scowlm with dis
    l "I will hold your accountable for your actions, but I have not abandoned you, Mylo."
    show loken n with dis
    l "And I do not believe [mc] has abandoned you either. His path has gone in a different direction. He is away. He is not gone."
    show loken nm with dis
    l "You are cared for. And I continue to believe in you. That will not change. You must remember this."
    show loken n with dis
    "..."
    m "How big is your knot?"
    show loken scowl at jolt
    l "Hm."
    m "Did [mc] ever fit it in his mouth? Did he unhinge his jaw and swallow it like a boa constrictor?"
    show loken scowlm with dis
    l "You are not funny."
    show loken scowl with dis
    m "Did you ever let him go to town on your hole? Bet you turn into a whining little bitch when he splits you open like a sexy coin purse."
    show loken roll at jolt
    "Exasperated, Loken stands."
    show loken scowlm with dis
    l "I will find an elevated position to keep watch."
    show loken scowl with dis
    l "Go and join Edias. This conversation is over."
    hide loken with dis
    "Heh. That was easy."
    "I jump up without a word, unclipping my belt and dropping it by the fire. My pistols land with a dull thud before I head off to go and annoy Ed."
    stop background2 fadeout 3
    play sound2 "audio/pond_ambience.ogg" fadein 3
    scene bgpond with swipe
    "To Ed's credit, it's a pretty nice pond. Open and not too deep, with frogs and crickets doing their thing nearby."
    if persistent.nsfwon == True:
        "I find him waist-deep, cupping the water and gently tipping it over his shoulders to get his pelt wet. Why he doesn't just dive in is beyond me."
        show edn n:
            subpixel True
            xanchor 0.5
            yanchor 0.5
            xalign 0.45
            yalign -2.0
            zoom 0.8
        m "Hey."
        play sound "audio/thud.ogg"
        play sound3 "audio/pond_splash.ogg" noloop
        show edn shock at centere1 with moveff
        e "{b}Mylo?!{/b}" with hpunch
        "Like a ferret taking a lightning bolt to the taint, Ed flails around in abject horror, turning the serene pond into a raging whirlpool of displaced water and flustered otter."
        show edn scowl at jolt
        "I shield my face from the droplets, waiting patiently for him to calm his tits. He turns his back to me, head half-turned so I can see his face scrunched up in apocalyptic fury."
        show edn shout at jolt
        e "{b}What the hell, mate?!{/b}"
        show edn scowl with dis
        m "I can still see your ass."
        show edn shout at jolt
        e "You scared the shit outta' me!"
        show edn scowl with dis
        "I throw off every bit of kit I'm wearing and start wading into the pool. He immediately protests by trying to splash me with his club-like tail."
        show edn shout at jolt
        e "Hey! Piss off! Wait your bloody turn!"
        show edn scowl with dis
        m "What's the problem? It's nothing you haven't seen before."
        show edn scowl at jolt
        "I shoot him a 'wha'cha gonna' do?' shrug of innocence. He just glares, quietly fuming."
        m "Anyway, I needed to borrow your soap."
        show edn blush2 at jolt
        e "{b}Ugh.{/b}"
        m "And I needed to get away from the dog. He kept {i}talking{/i} to me."
        show edn roll at jolt
        e "Wow. Talking. So rude."
        show edn angry with dis
        m "Right? The guy's lectures seal my asshole shut like a fucking tomb."
        show edn roll with dis
        e "Can't you survive five minutes without me?"
        m "I survived five {i}years{/i} without you."
        show edn angry with dis
        e "{i}Barely.{/i}"
        show edn wat with dis
        "He peeks over at my shoulder, then makes a childish gagging sound."
        show edn nm with dis
        e "You gotta' take better care of your fur, man. Look, your back is all matted."
        show edn n with dis
        m "I mean, I use shampoo. Often. Sometimes. When I'm drunk. Or bored. Or when people start vomiting around me."
        show edn angry with dis
        e "Uh huh. What kind of shampoo?"
        m "Blood and spunk. Obviously."
        show edn roll with dis
        e "Your dreadlocks are {i}fucked.{/i}"
        m "They're meant to look like that. The woman who did them was a Razorback shaman. It's part of their style. Expensive, too."
        show edn angry at jolt
        e "Let me guess. You paid her with anal sex, or something."
        m "I gave her some Salvage I'd found, helped clear up some trouble with her neighbours, fixed her leaking roof and treated her to some fine ale I'd come across."
        show edn nm with dis
        e "Oh. Surprisingly nice, for you."
        show edn n with dis
        m "Then I smashed her back out."
        show edn roll at jolt
        e "Aaaand there it is."
        show edn nm with dis
        e "Turn around and hold still a second."
        play sound3 "audio/pond_splash2.ogg" noloop
        hide edn with dis
        "I do so. Ed's bulk swirls the water as he wades up behind me. Then, he ruthlessly starts stabbing my shoulder blades with something that feels like a knuckle-duster."
        m "{b}Argh!{/b} What the fuck {b}is{/b} that?!" with hpunch
        e "It's a {i}brush.{/i} I'm {i}brushing{/i} your fur. Stop whining, you baby."
        m "Why do you have a brush?! You don't even need it, you hydrophobic cunt!"
        e "Just keep {b}still!{/b}"
        m "{b}Ngh!{/b} Dig harder, I don't think you quite reached my {i}spine{/i} yet!" with hpunch
        e "Mate, you've got {i}so{/i} many mats."
        m "Those are my {b}muscles{/b}, you ass!" with hpunch
        e "I've gotta' put a {i}little{/i} pressure on them just to get the brush through. Pretend it's a back-rub."
        m "{size=40}{b}Arrrgghh!{/b} Ed, that's a {b}bone!{/b}{/size}" with hpunch
        e "Almost got it... there! Eh, well, that's got the worst of them at least."
        m "Fucking hell, can I borrow that thing in case we need someone flayed?"
        e "For a legendary gang-killer, you can be a real bitch."
        e "Here, take the soap bar. It's scented. You'll like the smell – it's elderberry."
        m "I wanna' smell {i}your{/i} elder berries."
        e "Ugh..."
        show edn n at lefte1
        show mylon grin at righte1
        with moveinleft
        m "Ahhh! I should really do this more often."
        show edn angry at jolt
        e "What? {i}Cleaning?{/i}"
        show mylon nm with dis
        m "Yeah, that. Out in the breeze, cocks to the wind. It's like we're one with nature."
        show edn roll at jolt
        show mylon n with dis
        e "Sometimes I wanna' make your face one with my fist."
        show mylon smirk with dis
        m "I'm already aroused. No need for the hard sell."
        show edn nm
        show mylon n
        with dis
        e "If it was {i}anyone{/i} else but you, I'd have killed you for invading my pond."
        show mylon roll at jolt
        show edn n with dis
        m "Chill out. You've already seen everything I have."
        show edn blush2 at jolt
        e "Can we, like-... {i}not{/i} bring that up?"
        show mylon shock with dis
        m "Seriously! You're {i}still{/i} shy about that night?"
        show edn blush with dis
        e "I'm not shy! I just-... it wasn't-... how I pictured it going..."
        show mylon sad with dis
        m "Ah... you really regret what happened?"
        show edn shout at jolt
        e "What? No! No, just-... {b}shut up!{/b}"
        show edn blush2
        show mylon nm
        with dis
        m "Ed, it's fine. Everyone was fucking. It was an Indulgence. Our first Indulgence."
        show edn blush2 at jolt
        show mylon n with dis
        e "First and {i}only.{/i}"
        show mylon nm with dis
        m "You didn't attend one while I was gone?"
        show edn blush2 at jolt
        show mylon n with dis
        e "I didn't {i}feel{/i} like it."
        show mylon nm with dis
        m "You got in the spirit easy enough when I was there."
        show edn angry
        show mylon n
        with dis
        e "I didn't {i}plan{/i} on-... {i}anything{/i} that night. Just went there for the vibes."
        show mylon roll at jolt
        m "Then you took enough Flare to make your cock a diamond."
        show edn roll at jolt
        e "Everyone else was doing it! I was just following your lead! You went off and-... did your {i}thing{/i}. With that lady."
        show mylon smile
        show edn blush
        with dis
        m "You wouldn't {i}believe{/i} the stud I got with afterwards. I even remember his exact words-"
        show edn blush2 at jolt
        e "Ugh. Here we fucking go."
        show mylon smirk at jolt
        m "{i}'Mate... I know you like guys too... I took too much Flare... suck my dick! Please!'{/i}"
        show edn scowl at jolt
        e "I was-... I was {b}really{/b} pent up, okay? I got carried away."
        show mylon roll at jolt
        show edn blush with dis
        m "I liked the part when you shoved me down so far I could lick your nuts on the downstroke."
        show edn shout at jolt
        e "{b}Mylo!{/b}" with hpunch
        show mylon sad
        show edn blush2
        with dis
        m "Are you {i}really{/i} that embarrassed about it? We talked it through after. It was fun. Is it because my cock isn't barbed?"
        show edn scowl at jolt
        e "What?! No, it's-"
        show edn blush
        show mylon smile
        with dis
        m "Or is it cos' I've got an innie and you've got an outie? Look, diversity is {i}really{/i} important."
        show edn roll at jolt
        show mylon n with dis
        e "No. Your cock is {i}fine.{/i}"
        show mylon wat at jolt
        m "Just {i}fine?{/i}"
        show edn blush2
        show mylon n
        with dis
        e "Shut up! I just-... ugh. Mate, I still feel guilty sometimes... I pulled you away from the main event just so-... tch. You were the only one there who knew about me and-..."
        show mylon nm with dis
        m "If I thought it'd make things weird, or that you couldn't handle it, I'd have said so."
        show mylon n
        show edn blush
        with dis
        e "...Sooo, you don't regret it either?"
        show mylon nm with dis
        m "As a one-off bit of fun between friends? Nope. You've still got the best dick I ever sucked."
        show edn wat
        show mylon n
        with dis
        e "...Really?"
        show mylon nm with dis
        m "Really."
        show edn blush2
        show mylon n
        with dis
        e "Huh."
        "..."
        show edn wat with dis
        "He looks at me. I look back at him."
        show mylon wat at jolt
        m "What?"
        show edn nm with dis
        e "Nothing! Just-... we never really talked about it again."
        show mylon nm
        show edn n
        with dis
        m "Never really needed to. I mean, it was fun. I didn't want to push you for more."
        show edn nm
        show mylon n
        with dis
        e "You mean like-... butt stuff?"
        show mylon wat
        show edn n
        with dis
        m "No! I meant I didn't wanna' make our friendship weird!"
        show edn wat with dis
        e "{size=18}Why would butt stuff make it weird?{/size}"
        show mylon roll at jolt
        m "Butt-fucking is higher on the sex hierarchy than sucking dick, you spanner."
        show edn scowl at jolt
        e "No it isn't. Sucking someone's dick is way more intimate."
        show mylon wat at jolt
        m "What? No! It goes holding hands, then kissing, then noshing their jewels, {b}then{/b} fucking their ass."
        show edn shout at jolt
        e "No! Sucking someone's dick takes way more effort! Getting fucked means you just-... lie there!"
        show mylon roll at jolt
        show edn scowl with dis
        m "You think I just {i}lie there{/i}...?"
        show edn shout at jolt
        e "Well what the bloody hell else are you supposed to do?!"
        show edn blush2
        show mylon wat
        with dis
        m "Gods, Ed, am I seriously still the only person you've ever fooled around with?"
        show edn scowl at jolt
        e "Yeah, so what? My point still stands."
        show mylon sad with dis
        m "Well, so does mine. You're too good for me, Ed. You don't need me ruining everything you are by getting even closer."
        show edn blush with dis
        e "Don't say that. I might've-... well. Done more, y'know?"
        show mylon wat with dis
        m "More?"
        show edn blush with dis
        e "Yeah."
        show mylon wat at jolt
        m "...So butt stuff?"
        show edn shout at jolt
        e "{b}No!{/b} I meant-... ugh, see? Now you're making it weird!"
        show mylon roll
        show edn roll
        with dis
        m "It's not weird. We're just friends. Lifelong buddies. Partners. What's a suck-job between friends?"
        show edn nm
        show mylon n
        with dis
        e "Right. It's not weird. It's fine."
        show edn blush2 with dis
        e "Like, it {i}was{/i} fun... and it's not like I get it from anywhere else."
        show mylon smirk with dis
        m "Please. Half the ladies in Illayla would stamp each other to death for a chance to suck your cock. Lucky me."
        show edn blush
        show mylon sad
        with dis
        m "I mean, I hooked up with those women but-... yeah, dropped them like a stone when you started getting handsy."
        show edn blush2 at jolt
        e "But not in a weird way!"
        show mylon wat at jolt
        m "Yeah! No, not weird! Totally casual. Still friends."
        show edn blush2 at jolt
        e "Still friends. Nothing changed."
        show mylon roll at jolt
        m "Right. So neither of us made a big deal about it."
        show edn blush at jolt
        e "Right. That's why we haven't needed to talk about it."
        show mylon roll at jolt
        m "Right. That's why we don't need to talk about it now."
        show edn blush at jolt
        e "Right."
        show edn blush2
        show mylon sad
        with dis
        "..."
        show edn wat
        show mylon n
        with dis
        e "Mate, how many women were you with that night?"
        show mylon nm with dis
        m "Uh. I think three?"
        show edn blush
        show mylon n
        with dis
        e "Oh, shit... have you ever, like-... met them?"
        show edn wat
        show mylon wat
        with dis
        m "Met who?"
        show edn nm with dis
        e "Y'know. Your... {i}kids?{/i}"
        show edn n
        show mylon nm
        with dis
        m "Didn't sire any."
        show edn angry
        show mylon n
        with dis
        e "How do you know?"
        show mylon nm with dis
        m "You can't get pregnant the ways we did it."
        show edn roll at jolt
        show mylon n with dis
        e "I shouldn't have asked."
        show mylon roll with dis
        m "Kids aren't my thing anyway. I don't like the idea of one of my orgasms having a face."
        show edn blush2 with dis
        e "I hate this. I hate that."
        show edn grin
        show mylon n
        with dis
        e "But hey, for the best. The last thing Illayla needs is another Mylo running around."
        show mylon smile
        show edn n
        with dis
        m "We'd end up shooting each other over who gets ownership of you."
        show edn grin at jolt
        e "Nahhh, I could handle two Mylos."
        show mylon smirk at jolt
        show edn blush with dis
        m "Nope. We'd be spit-roasting you by sundown and high-fiving over your cum-sodden back."
        show edn roll at jolt
        e "Ugh..."
        hide mylon
        hide edn
        with dis
        "A bitter cold wind is starting to kick up. I can already feel it sinking into my bones."
        show edn n at centere1 with dis
        m "It's getting chilly. I think I'm clean enough now."
        show edn angry with dis
        e "Mate, I don't think you'll ever be clean."
        show edn n with dis
        m "Meet you back at camp. Loken's got watch tonight, so get some shut-eye."
        show edn nm with dis
        e "I'll try. You know I don't sleep well in the wilds."
        show edn n with dis
        m "You need to relax. Want me to blow you again?"
        show edn roll at jolt
        e "Shut up."
        "He's so easily flustered. It's adorable."
        hide edn with dis
        "Never change, Ed."
    else:
        "I find him waist-deep, cupping the water and gently tipping it over his shoulders to get his pelt wet. Why he doesn't just dive in is beyond me."
        show edc n:
            subpixel True
            xanchor 0.5
            yanchor 0.5
            xalign 0.45
            yalign -2.0
            zoom 0.8
        m "Hey."
        play sound "audio/thud.ogg"
        play sound3 "audio/pond_splash.ogg" noloop
        show edc shock at centere1 with moveff
        e "{b}Mylo?!{/b}" with hpunch
        "Like a ferret taking a lightning bolt to the taint, Ed flails around in abject horror, turning the serene pond into a raging whirlpool of displaced water and flustered otter."
        show edc scowl at jolt
        "I shield my face from the droplets, waiting patiently for him to calm his tits. He turns his back to me, head half-turned so I can see his face scrunched up in apocalyptic fury."
        show edc shout at jolt
        e "{b}What the hell, mate?!{/b}"
        show edc scowl with dis
        m "I can still see your ass."
        show edc shout at jolt
        e "You scared the shit outta' me!"
        show edc scowl with dis
        "I throw off every bit of kit I'm wearing and start wading into the pool. He immediately protests by trying to splash me with his club-like tail."
        show edc shout at jolt
        e "Hey! Piss off! Wait your bloody turn!"
        show edc scowl with dis
        m "What's the problem? It's nothing you haven't seen before."
        show edc scowl at jolt
        "I shoot him a 'wha'cha gonna' do?' shrug of innocence. He just glares, quietly fuming."
        m "Anyway, I needed to borrow your soap."
        show edc blush2 at jolt
        e "{b}Ugh.{/b}"
        m "And I needed to get away from the dog. He kept {i}talking{/i} to me."
        show edc roll at jolt
        e "Wow. Talking. So rude."
        show edc angry with dis
        m "Right? The guy's lectures seal my asshole shut like a fucking tomb."
        show edc roll with dis
        e "Can't you survive five minutes without me?"
        m "I survived five {i}years{/i} without you."
        show edc angry with dis
        e "{i}Barely.{/i}"
        show edc wat with dis
        "He peeks over at my shoulder, then makes a childish gagging sound."
        show edc nm with dis
        e "You gotta' take better care of your fur, man. Look, your back is all matted."
        show edc n with dis
        m "I mean, I use shampoo. Often. Sometimes. When I'm drunk. Or bored. Or when people start vomiting around me."
        show edc angry with dis
        e "Uh huh. What kind of shampoo?"
        m "Blood and spunk. Obviously."
        show edc roll with dis
        e "Your dreadlocks are {i}fucked.{/i}"
        m "They're meant to look like that. The woman who did them was a Razorback shaman. It's part of their style. Expensive, too."
        show edc angry at jolt
        e "Let me guess. You paid her with anal sex, or something."
        m "I gave her some Salvage I'd found, helped clear up some trouble with her neighbours, fixed her leaking roof and treated her to some fine ale I'd come across."
        show edc nm with dis
        e "Oh. Surprisingly nice, for you."
        show edc n with dis
        m "Then I smashed her back out."
        show edc roll at jolt
        e "Aaaand there it is."
        show edc nm with dis
        e "Turn around and hold still a second."
        play sound3 "audio/pond_splash2.ogg" noloop
        hide edc with dis
        "I do so. Ed's bulk swirls the water as he wades up behind me. Then, he ruthlessly starts stabbing my shoulder blades with something that feels like a knuckle-duster."
        m "{b}Argh!{/b} What the fuck {b}is{/b} that?!" with hpunch
        e "It's a {i}brush.{/i} I'm {i}brushing{/i} your fur. Stop whining, you baby."
        m "Why do you have a brush?! You don't even need it, you hydrophobic cunt!"
        e "Just keep {b}still!{/b}"
        m "{b}Ngh!{/b} Dig harder, I don't think you quite reached my {i}spine{/i} yet!" with hpunch
        e "Mate, you've got {i}so{/i} many mats."
        m "Those are my {b}muscles{/b}, you ass!" with hpunch
        e "I've gotta' put a {i}little{/i} pressure on them just to get the brush through. Pretend it's a back-rub."
        m "{size=40}{b}Arrrgghh!{/b} Ed, that's a {b}bone!{/b}{/size}" with hpunch
        e "Almost got it... there! Eh, well, that's got the worst of them at least."
        m "Fucking hell, can I borrow that thing in case we need someone flayed?"
        e "For a legendary gang-killer, you can be a real bitch."
        e "Here, take the soap bar. It's scented. You'll like the smell – it's elderberry."
        m "I wanna' smell {i}your{/i} elder berries."
        e "Ugh..."
        show edc n at lefte1
        show myloc grin at righte1
        with moveinleft
        m "Ahhh! I should really do this more often."
        show edc angry at jolt
        e "What? {i}Cleaning?{/i}"
        show myloc nm with dis
        m "Yeah, that. Out in the breeze, cocks to the wind. It's like we're one with nature."
        show edc roll at jolt
        show myloc n with dis
        e "Sometimes I wanna' make your face one with my fist."
        show myloc smirk with dis
        m "I'm already aroused. No need for the hard sell."
        show edc nm
        show myloc n
        with dis
        e "If it was {i}anyone{/i} else but you, I'd have killed you for invading my pond."
        show myloc roll at jolt
        show edc n with dis
        m "Chill out. You've already seen everything I have."
        show edc blush2 at jolt
        e "Can we, like-... {i}not{/i} bring that up?"
        show myloc shock with dis
        m "Seriously! You're {i}still{/i} shy about that night?"
        show edc blush with dis
        e "I'm not shy! I just-... it wasn't-... how I pictured it going..."
        show myloc sad with dis
        m "Ah... you really regret what happened?"
        show edc shout at jolt
        e "What? No! No, just-... {b}shut up!{/b}"
        show edc blush2
        show myloc nm
        with dis
        m "Ed, it's fine. Everyone was fucking. It was an Indulgence. Our first Indulgence."
        show edc blush2 at jolt
        show myloc n with dis
        e "First and {i}only.{/i}"
        show myloc nm with dis
        m "You didn't attend one while I was gone?"
        show edc blush2 at jolt
        show myloc n with dis
        e "I didn't {i}feel{/i} like it."
        show myloc nm with dis
        m "You got in the spirit easy enough when I was there."
        show edc angry
        show myloc n
        with dis
        e "I didn't {i}plan{/i} on-... {i}anything{/i} that night. Just went there for the vibes."
        show myloc roll at jolt
        m "Then you took enough Flare to make your cock a diamond."
        show edc roll at jolt
        e "Everyone else was doing it! I was just following your lead! You went off and-... did your {i}thing{/i}. With that lady."
        show myloc smile
        show edc blush
        with dis
        m "You wouldn't {i}believe{/i} the stud I got with afterwards. I even remember his exact words-"
        show edc blush2 at jolt
        e "Ugh. Here we fucking go."
        show myloc smirk at jolt
        m "{i}'Mate... I know you like guys too... I took too much Flare... suck my dick! Please!'{/i}"
        show edc scowl at jolt
        e "I was-... I was {b}really{/b} pent up, okay? I got carried away."
        show myloc roll at jolt
        show edc blush with dis
        m "I liked the part when you shoved me down so far I could lick your nuts on the downstroke."
        show edc shout at jolt
        e "{b}Mylo!{/b}" with hpunch
        show myloc sad
        show edc blush2
        with dis
        m "Are you {i}really{/i} that embarrassed about it? We talked it through after. It was fun. Is it because my cock isn't barbed?"
        show edc scowl at jolt
        e "What?! No, it's-"
        show edc blush
        show myloc smile
        with dis
        m "Or is it cos' I've got an innie and you've got an outie? Look, diversity is {i}really{/i} important."
        show edc roll at jolt
        show myloc n with dis
        e "No. Your cock is {i}fine.{/i}"
        show myloc wat at jolt
        m "Just {i}fine?{/i}"
        show edc blush2
        show myloc n
        with dis
        e "Shut up! I just-... ugh. Mate, I still feel guilty sometimes... I pulled you away from the main event just so-... tch. You were the only one there who knew about me and-..."
        show myloc nm with dis
        m "If I thought it'd make things weird, or that you couldn't handle it, I'd have said so."
        show myloc n
        show edc blush
        with dis
        e "...Sooo, you don't regret it either?"
        show myloc nm with dis
        m "As a one-off bit of fun between friends? Nope. You've still got the best dick I ever sucked."
        show edc wat
        show myloc n
        with dis
        e "...Really?"
        show myloc nm with dis
        m "Really."
        show edc blush2
        show myloc n
        with dis
        e "Huh."
        "..."
        show edc wat with dis
        "He looks at me. I look back at him."
        show myloc wat at jolt
        m "What?"
        show edc nm with dis
        e "Nothing! Just-... we never really talked about it again."
        show myloc nm
        show edc n
        with dis
        m "Never really needed to. I mean, it was fun. I didn't want to push you for more."
        show edc nm
        show myloc n
        with dis
        e "You mean like-... butt stuff?"
        show myloc wat
        show edc n
        with dis
        m "No! I meant I didn't wanna' make our friendship weird!"
        show edc wat with dis
        e "{size=18}Why would butt stuff make it weird?{/size}"
        show myloc roll at jolt
        m "Butt-fucking is higher on the sex hierarchy than sucking dick, you spanner."
        show edc scowl at jolt
        e "No it isn't. Sucking someone's dick is way more intimate."
        show myloc wat at jolt
        m "What? No! It goes holding hands, then kissing, then noshing their jewels, {b}then{/b} fucking their ass."
        show edc shout at jolt
        e "No! Sucking someone's dick takes way more effort! Getting fucked means you just-... lie there!"
        show myloc roll at jolt
        show edc scowl with dis
        m "You think I just {i}lie there{/i}...?"
        show edc shout at jolt
        e "Well what the bloody hell else are you supposed to do?!"
        show edc blush2
        show myloc wat
        with dis
        m "Gods, Ed, am I seriously still the only person you've ever fooled around with?"
        show edc scowl at jolt
        e "Yeah, so what? My point still stands."
        show myloc sad with dis
        m "Well, so does mine. You're too good for me, Ed. You don't need me ruining everything you are by getting even closer."
        show edc blush with dis
        e "Don't say that. I might've-... well. Done more, y'know?"
        show myloc wat with dis
        m "More?"
        show edc blush with dis
        e "Yeah."
        show myloc wat at jolt
        m "...So butt stuff?"
        show edc shout at jolt
        e "{b}No!{/b} I meant-... ugh, see? Now you're making it weird!"
        show myloc roll
        show edc roll
        with dis
        m "It's not weird. We're just friends. Lifelong buddies. Partners. What's a suck-job between friends?"
        show edc nm
        show myloc n
        with dis
        e "Right. It's not weird. It's fine."
        show edc blush2 with dis
        e "Like, it {i}was{/i} fun... and it's not like I get it from anywhere else."
        show myloc smirk with dis
        m "Please. Half the ladies in Illayla would stamp each other to death for a chance to suck your cock. Lucky me."
        show edc blush
        show myloc sad
        with dis
        m "I mean, I hooked up with those women but-... yeah, dropped them like a stone when you started getting handsy."
        show edc blush2 at jolt
        e "But not in a weird way!"
        show myloc wat at jolt
        m "Yeah! No, not weird! Totally casual. Still friends."
        show edc blush2 at jolt
        e "Still friends. Nothing changed."
        show myloc roll at jolt
        m "Right. So neither of us made a big deal about it."
        show edc blush at jolt
        e "Right. That's why we haven't needed to talk about it."
        show myloc roll at jolt
        m "Right. That's why we don't need to talk about it now."
        show edc blush at jolt
        e "Right."
        show edc blush2
        show myloc sad
        with dis
        "..."
        show edc wat
        show myloc n
        with dis
        e "Mate, how many women were you with that night?"
        show myloc nm with dis
        m "Uh. I think three?"
        show edc blush
        show myloc n
        with dis
        e "Oh, shit... have you ever, like-... met them?"
        show edc wat
        show myloc wat
        with dis
        m "Met who?"
        show edc nm with dis
        e "Y'know. Your... {i}kids?{/i}"
        show edc n
        show myloc nm
        with dis
        m "Didn't sire any."
        show edc angry
        show myloc n
        with dis
        e "How do you know?"
        show myloc nm with dis
        m "You can't get pregnant the ways we did it."
        show edc roll at jolt
        show myloc n with dis
        e "I shouldn't have asked."
        show myloc roll with dis
        m "Kids aren't my thing anyway. I don't like the idea of one of my orgasms having a face."
        show edc blush2 with dis
        e "I hate this. I hate that."
        show edc grin
        show myloc n
        with dis
        e "But hey, for the best. The last thing Illayla needs is another Mylo running around."
        show myloc smile
        show edc n
        with dis
        m "We'd end up shooting each other over who gets ownership of you."
        show edc grin at jolt
        e "Nahhh, I could handle two Mylos."
        show myloc smirk at jolt
        show edc blush with dis
        m "Nope. We'd be spit-roasting you by sundown and high-fiving over your cum-sodden back."
        show edc roll at jolt
        e "Ugh..."
        hide myloc
        hide edc
        with dis
        "A bitter cold wind is starting to kick up. I can already feel it sinking into my bones."
        show edc n at centere1 with dis
        m "It's getting chilly. I think I'm clean enough now."
        show edc angry with dis
        e "Mate, I don't think you'll ever be clean."
        show edc n with dis
        m "Meet you back at camp. Loken's got watch tonight, so get some shut-eye."
        show edc nm with dis
        e "I'll try. You know I don't sleep well in the wilds."
        show edc n with dis
        m "You need to relax. Want me to blow you again?"
        show edc roll at jolt
        e "Shut up."
        "He's so easily flustered. It's adorable."
        hide edc with dis
        "Never change, Ed."
    stop sound2 fadeout 6
    stop background2 fadeout 6
    show bgblack with dis_m
    "Nothing left but to settle in for the night."
    play sound2 "audio/flames.ogg" fadein 6
    show emberr1 onlayer front
    show emberr2 onlayer front
    show embero1 onlayer front
    show embero2 onlayer front
    "But the nights bring their own problems."
    play sound3 "audio/dream_screams.ogg" fadein 6
    "Their own nightmares."
    "Dreams of fire. Dreams of blood. Dreams of bones painted black."
    "Memories so dark I buried them alongside my duties to Illayla."
    "My own thoughts. Dangerous company."
    play sound "audio/d_scream.ogg"
    pause 0.1
    show image "images/fx/e9.webp"
    pause .05
    show image "images/fx/e10.webp"
    pause .05
    show image "images/fx/e11.webp"
    pause .05
    show image "images/fx/e12.webp"
    pause .05
    show image "images/fx/e13.webp"
    pause .05
    play sound "audio/blast2.ogg"
    show bgvillager
    show firem onlayer front
    show fire onlayer front
    show fire_small
    m "{size=40}Ed! Where are you?!{/size}" with hpunch
    m "{size=40}[mc]?! Aeyon! Anyone?!{/size}" with hpunch
    "I've never seen so much blood. I've never heard screams so loud. I've never seen black that tears apart the night."
    "I roll onto the dirt. It feels hot and sticky, just like the air all around us. The village is burning down."
    "There's no heroics. No helping hands. No saviours. Just death and terror."
    "Is this my future? My life as Blackrunner? I... I can't stand up to {i}this{/i}."
    m "{size=18}[mc]...?{/size}"
    m "{size=18}H-... help...{/size}"
    play sound "audio/boom1.ogg"
    show image "images/fx/red.webp" onlayer front:
        alpha 0
        linear .1 alpha 1
        linear .3 alpha 0
    scene image "images/fx/breach_flash.png"
    hide firem onlayer front
    hide fire onlayer front
    stop sound2
    stop sound3
    play sound4 "audio/thunder1.ogg" noloop
    play sound5 "audio/bz_wind.ogg"
    pause 3
    m "{size=23}Can't do it.{/size}"
    a "Do what?"
    m "{size=23}Be a Blackrunner.{/size}"
    m "{size=23}I-... {w}I can still {i}see{/i} it.{/size}"
    window hide
    play sound5 "audio/thunder4.ogg" noloop
    pause 0.1
    show image "images/fx/breach/breach_l1.png":
        alpha 1
        pause 0.1
        linear 0.5 alpha 0
    pause .1
    show image "images/fx/breach/breach_l2.png":
        alpha 1
        pause 0.1
        linear 0.5 alpha 0
    pause .8
    play sound "audio/d_bram.ogg"
    pause .8
    play sound2 "audio/d_scream.ogg" noloop
    show image "images/fx/breach/breach_flash.png":
        alpha 1
        pause 0.2
        linear 1 alpha 0
    show image "images/fx/breach/breach_l3.png":
        alpha 1
        pause 0.2
        linear 1 alpha 0
    show image "images/fx/breach/infant_a.png":
        alpha 1
        pause 0.2
        linear 1 alpha 0
    pause .1
    stop sound2
    stop sound4
    stop sound5
    hide emberr1 onlayer front
    hide emberr2 onlayer front
    hide embero1 onlayer front
    hide embero2 onlayer front
    play sound "audio/boom1.ogg"
    play background "audio/night_atmos.ogg"
    play sound2 "audio/heartbeat1.ogg"
    scene bgforest_night
    camera at weak_pant_idle(bob=9, pant=2.5, base_zoom=1.07)
    show intro_mist
    window auto
    m "{b}Ngh!{/b}" with hpunch
    "Aside from the rapid beating of my heart smashing against my ribcage, and the broken rhythm of my frantic breathing, all is silent."
    stop sound2 fadeout 4
    play sound "audio/ed_snore.ogg"
    "Ed is sleeping soundly with his head on his pack, mouth slightly ajar, snoring like a wild boar."
    "Loken is perched against a tree, head dipped forward, eyes shut. His ears are still perked up. Even in his sleep, he's alert."
    "Insects chirp. The breeze whispers around me. The stars blink down in confusion at the sweating cat sitting bolt upright by a smouldering campfire."
    m "{size=18}Great... fantastic. Just fucking-... great.{/size}"
    "Every Blackrunner has nightmares. I've had them as long as I remember. As if being regarded by common folk like a cat that just lovingly gobbed a dead mouse on their carpet wasn't enough for us."
    "I stopped trying to discern the meaning of my dreams a while ago. If my subconscious serves me plates of shit every night, excuse me if I decide to search for food elsewhere."
    "The dream might be over, but the anxiety still hangs on me like a noose. The longer I sit still, the more it tightens. I need a walk."
    "Freezing but unable to care, I get up. I've got nothing on save my pants – the icy chill is a pain that's soothing."
    scene bgforest_night2
    show intro_mist
    with swipe
    "In a clearing, I find a broad tree trunk to lean my back on. I feel worse now. Breathless and anxious, like I'm standing outside of myself. My heartbeat thrums agonisingly in my head."
    "I slide down the trunk, teeth bared at the intense pain as the bark grinds and scrapes the flesh beneath my fur. I relish it while it lasts, but the darkness only returns once I'm still."
    "I pat my pockets down, searching for the one vague relief I have. Head feels heavy. Can't stop trembling, sitting in the broken mess of shattered parts that make me."
    play sound "audio/pills_here.ogg"
    "I find my prize – a tiny bottle. It rattles as I pull it free, and there's a painful pop as I flick the lid off. No idea if the bitch shaman who gave me these pills knew what the hell she was talking about."
    "Take two when you feel the symptoms, she said. I groan, exhausted, and pour five into my hand, throwing them back with an arch of my neck. What does it matter? They don't fucking work."
    show bgblack with dis2
    "I exhale, as if it'll somehow exorcise the weight of my own mind, and rest my head against the tree, eyes drifting shut. Feels like the world is spinning. My ears are buzzing. Tch... I could still be dreaming for all I know."
    "It's all so routine now. Panic, fear, breakdowns."
    "Too mundane to even feel a glimmer of hope."
    pause 1.5
    play sound "audio/squirrel1.ogg"
    pause .8
    hide bgblack with dis2
    "My eyes crack open. I'm not alone after all. A squirrel clings to the tree above me. Its tiny, stupid face twitches as it hops down a little closer."
    play sound "audio/squirrel2.ogg"
    "It doesn't seem skittish. It inches closer with the same macabre curiosity it'd show finding a corpse."
    show bgnight_sky with dis2
    "My fuzzy vision flicks to the moon instead. It's so fucked up that I can see something so far away."
    "People think it's relaxing to look at the sky. It just makes me feel... {w}small."
    play sound2 "audio/heartbeat1.ogg" fadein 4
    "{i}Don't think... don't think of anything...{/i}"
    "But I can't empty my head. Thoughts sewn into me like nails, and they dig a little deeper with every breath. I blow into my cheeks, snarling, as if some action will ground me... it doesn't."
    "{i}Every time I shut my eyes, I see his face.{/i}"
    "Fucking [mc]. Can't you just-... stop? Stop existing in me. I can't cut you out if you're not even here."
    "You knew what state I was in... and you still left."
    play sound3 "audio/drone1.ogg" fadein 4
    show emberr1 onlayer front
    "{i}Then there's fire. Blood. Bodies. The stench of gunpowder.{/i}"
    "Memories flash. First one, then hundreds. Bodies I've left to rot – bloodied, burned or torn apart with bullets."
    play sound6 "audio/intro/intro_screams2.ogg" fadein 5
    "Faces that stare back. Devour my soul. Faces I made still forever. Not one of them a remedy, a redemption or a victory."
    "{i}All I leave is fire. Smoke. Death.{/i}"
    m "{size=18}Ngh, fu-... damn it...{/size}"
    show embero1 onlayer front
    "{i}It grows. Fierce, unending flames swallowing people. I could choke on the heat.{/i}"
    play sound "audio/squirrel2.ogg"
    "The squirrel is back. Rustling near my shoulder. Sniffing me. Even {i}it{/i} knows I'm messed up."
    m "{size=17}Leave me alone...{/size}"
    play sound4 "audio/intro/intro_fire.ogg" fadein 5
    "{i}I don't wanna' drown. I don't wanna' drown. I don't wanna' drown...{/i}"
    show image "images/fx/pain.webp":
        alpha .6
        linear .5 alpha .4
        linear .5 alpha .6
        repeat
    with dis3
    m "{size=17}Ngh! Fuck it, I-... I can't...{/size}"
    "Focus on-... on nothing. Don't get distracted."
    play sound "audio/squirrel1.ogg"
    "The squirrel hops closer. Too close. Its nose twitches. It doesn't fear me."
    show embero2 onlayer front
    show emberr2 onlayer front
    sh "{i}Shh...{/i}"
    "{i}She's here now.{/i}"
    "{i}She's the trap. The vortex of pain. She can't save me.{/i}"
    "{i}Just leave me alone.{/i}"
    sh "{i}It's alright, kitten.{/i}"
    m "{i}Leave... {w}me-{/i}"
    scene bgforest_night2
    show image "images/fx/red.webp" onlayer front:
        alpha 0
        linear .1 alpha 1
        linear .3 alpha 0
    stop sound4
    stop sound3
    stop sound2
    stop sound6
    hide embero2 onlayer front
    hide emberr2 onlayer front
    hide embero1 onlayer front
    hide emberr1 onlayer front
    show intro_mist
    play sound "audio/squirrel_splat.ogg"
    m "{size=50}{b}-alone!{/b}{/size}" with hpunch
    "Something snaps. There's no warning. Just rage, panic and a blur of motion. My hand closes around warm fur and fragile bone. The thing squeals before I slam it into the tree. Again and again. Each slam is wet, warm and final."
    "For a heartbeat, the pressure in my chest breaks. Air floods back in. I draw breath like a man surfacing after drowning."
    "But it soon stops. I'm sitting, shaking, blood slick on my fingers. My pulse thunders then slows. Thin and awful sense creeps back in."
    "At my feet lies the squirrel. Broken, still and utterly dead."
    m "{size=18}No-... no...{/size}"
    "The world narrows to this small, ruined body. Moments ago it was alive - curious, fearless. It didn't know me. It didn't deserve me."
    "I touch it stupidly. As if that could undo anything."
    m "{size=18}I-... I'm sorry...{/size}"
    "My throat tightens until it hurts. Tears come, hot and humiliating."
    "I stroke its head with a trembling hand. There's nothing left in there to forgive me. That's what hurts the most."
    m "I'm sorry. I didn't mean to-..."
    m "{size=18}I'm sorry...{/size}"
    stop background fadeout 4
    window hide
    scene bgblack with dis_m
    camera
    pause 2
    play sound "audio/mylo_shot3.ogg"
    pause .45
    scene bgsky with hpunch
    play background "audio/outdoor_atmos.ogg"
    pause .1
    play sound2 "audio/birds_scatter.ogg" noloop
    pause 2.5
    window auto
    e "{size=60}{b}MYLOOO!{/b}{/size}" with hpunch
    scene bgforest2 with swipe
    "My eyes flick sideways from the row of small glass bottles I've lined up on a fallen tree. Ed is scrambling to his feet, his expression engorged with shock and fury."
    show ed scowl at centere2 with moveinleft
    m "Oh. Sorry. Did I wake you?"
    show ed shout at jolt
    e "{b}{size=45}What the hell are you doing?!{/size}{/b}" with hpunch
    show ed scowl with dis
    m "{size=15}Bored...{/size}"
    show ed wat at jolt
    e "What?!"
    show ed blush at jolt
    m "{b}{size=40}Bored!{/size}{/b}" with hpunch
    play sound "audio/mylo_shot4_fast.ogg"
    pause .2
    play sound2 "audio/bottle_smash1.ogg" noloop
    show ed shock at jolt
    "I try again – drawing and firing as fast as I can. One of the bottles explodes. Ed covers his ears." with hpunch
    show ed shout at jolt
    e "{b}You trying to wake the whole of the Hushed Lands, mate?!{/b}" with hpunch
    show ed scowl with dis
    m "{size=17}Too slow.{/size}"
    show ed wat with dis
    e "Slow?"
    m "Yesterday. That woman. My draw was too slow."
    show ed scowl at jolt
    e "Bullshit! You put her down before I could even blink!"
    "I holster the pistol again, eyeing the next bottle."
    show ed shock at jolt
    e "Wait, are-... are those my shampoo bottles?!"
    m "Yeah. I needed them. Target practice."
    play sound "audio/mylo_shot6.ogg"
    pause .2
    play sound2 "audio/bottle_smash2.ogg" noloop
    show ed shock at jolt
    "Bam." with hpunch
    show ed snarl at jolt
    e "{b}Hey!{/b} I had to trade a lot for that!" with hpunch
    show ed scowl with dis
    m "Relax. I'm only shooting the bottles. I emptied the shampoo out in a ditch somewhere."
    show ed roll at jolt
    e "Ugh. You're such a fucking child. There are easier ways to wake me up."
    show ed scowl with dis
    "Ed storms over to his precious little bottles, collecting them up."
    m "Spoilsport."
    show ed roll at jolt
    e "At least make it a {i}challenge{/i}."
    show ed n with dis
    m "I'm down. What do I get if I win?"
    show ed smile with dis
    e "I won't punch your face off."
    m "Well now I'm gonna' lose on purpose."
    show ed n with dis
    "He indicates the empty space ahead of us. Clutching one of the bottles, he pulls his arm back and prepares to throw."
    show ed nm with dis
    e "Ready?"
    show ed n with dis
    m "Ready."
    play sound "audio/ed_throw.ogg"
    show ed n at jolt
    "He throws the bottle with all his might. And that's {i}a lot{/i} of might."
    play sound "audio/mylo_shot2.ogg"
    pause .3
    play sound2 "audio/bottle_smash2.ogg" noloop
    "I draw and fire, hitting the flying target dead on." with hpunch
    show ed wat with dis
    m "Too easy."
    show ed roll at jolt
    e "Just warming you up, chap."
    show ed n with dis
    m "Give me a hard one."
    show ed smile at jolt
    e "You think about my hard one a lot, mate?"
    show ed n with dis
    m "Leave the sexual innuendos to me."
    show ed blush2 at jolt
    e "I'll do the-... the dick. My dick. In-... in your end-o."
    m "Valiant."
    hide ed with dis
    "He readies another bottle to throw, pulling his arm back-"
    "-but Loken appears behind him like a fucking spectre, grabbing his wrist and holding it in place."
    show ed blush at righte1
    show loken scowl at leftl1
    with moveinleft
    l "Enough."
    m "Oh, good. The fun-warden is awake."
    show loken scowl at jolt
    l "You should not fire these weapons, Mylo. They are loud."
    show ed nm with dis
    e "Did he wake you up too, Loken?"
    show ed n
    show loken nm
    with dis
    l "No. I have been scouting the route ahead."
    show loken n with dis
    m "And?"
    show loken nm with dis
    l "It is clear. None are travelling the path we must take. We will avoid the Blackzones."
    show loken wat at jolt
    l "Edias, you have travelled the Hushed Lands before?"
    show ed smile at jolt
    e "Yeah. We've done a few jobs down here."
    show loken scowl at jolt
    l "Good. Do not stray from the open paths. The Blackzone borders are narrow here. If you become lost, you will drown."
    show ed wat with dis
    e "I'm an otter. I can hold my breath for like three minutes."
    m "Or longer if you don't mind him dying."
    show ed scowl at jolt
    show loken scowlm with dis
    l "Not in this ocean."
    show loken scowl
    show ed sad
    with dis
    e "Aw."
    "Loken strolls over to our camp and stamps out the remains of our smouldering fire from the previous night."
    show ed n
    show loken nm
    with dis
    l "I will clear our campsite. You will begin walking. I will follow."
    show loken n with dis
    m "Still another few days' travel to the house of blood and marble."
    "I holster my pistol and crack my neck."
    m "Ready, Ed?"
    show ed smile at jolt
    e "Ready. Let's go, chap."
    scene bghl1 with dis_m
    pause 1
    "We're well off the map now."
    "The Hushed Lands. Malicious, cunning and intricate. It's a maze of tangled paths between walls of tree and stone that blot out the sun."
    "In Illayla, the Blackzones are miles apart. Here? You take one step off the many beaten paths, you're swallowed."
    "It's possible to live out here. Many do. Not the sprawling clans of Illayla, but hundreds of smaller settlements barely scratching out a living day by day."
    "Then there are the bandits. Ashlanders, mostly. Or rogue Blackrunners peddling Salvage to witless suckers in exchange for anything they want. It's a playground for the immoral, the savage or the outright stupid."
    "Ed and I have done jobs for people out here. Folks who want this object found, that person intimidated or those Ashlanders to back off."
    "I prefer the mysterious jobs myself. Those seemingly impossible puzzles where the solution would never occur to most normal people. And there are plenty of them where the Blackzones are concerned."
    scene bghl2 with dis_m
    pause 1
    e "Mate."
    show ed n at centere2 with moveinleft
    "My ears flick to Ed, who's striding at my side happily."
    show ed smile at jolt
    e "Just like old times, yeah?"
    m "Totally. So far I've trodden in two shits, a ditch and a pigeon."
    show ed nm with dis
    e "I missed this. Me and you. Against the world."
    show ed sad with dis
    e "Those five years were so long. I felt so alone."
    show ed n with dis
    m "Is that why you agreed to come so quickly?"
    show ed grin at jolt
    e "Can't believe you thought I'd refuse!"
    show ed n with dis
    m "I wasn't sure if you'd grown too mature and boring over those five years."
    show ed sad with dis
    e "Nah, chap. Not boring. {i}Bored{/i}, maybe."
    show ed blush2 with dis
    e "When you went off the rails, I thought about going after you. It's not like it would've been hard to track you down. Just follow the fires and the bodies."
    m "What stopped you?"
    show ed sad with dis
    e "I dunno'. Just had a hunch you were neck-deep in some dark shit. What if I made it worse?"
    show ed sad at jolt
    e "Maybe I should've tried anyway. After a while, I wasn't even sure you were alive. Sometimes I feel bad about it."
    show ed wat with dis
    m "I blew you off for five years and {b}you{/b} feel bad...?"
    show ed nm with dis
    e "I doubt even {i}you{/i} could blow me off that long. But if I'd known you were out there picking a fight with some Ashlander super-boss I might've been a bit more concerned."
    show ed n with dis
    m "You were better off out of that fight."
    show ed nm with dis
    e "Why, though? Why do you hate that guy?"
    show ed wat with dis
    m "Malphas? He silently controls most of the Hushed Lands and picks whoever he wants off from the shadows. Why don't {i}you?{/i}"
    show ed sad with dis
    e "Maybe we {i}need{/i} someone like him. Keeps the Ashlanders from getting out of control."
    m "Growing fat off slavery and smuggling bounties? Ambushing Mating Troupes to control which settlements prosper or die? Killing off Blackrunners that don't kneel down to suck his cock on demand?"
    m "Nah, fuck him. Guy needs to be shot."
    show ed n with dis
    m "Anyway, like it or not, you're already on his shit list."
    show ed shock at jolt
    e "What?! How?!"
    m "Some of the jobs we did have ties to him. The swine job is a good example."
    show ed shock at jolt
    e "That was Malphas's idea?!"
    show ed wat with dis
    m "Probably not his idea, but he was the one collecting the Salvage profits. I'm telling you, this guy is absolutely {i}everywhere.{/i}"
    show ed roll at jolt
    e "And you decided to make an enemy out of him. You're a fucking genius, mate."
    show ed wat with dis
    m "At least he wasn't {i}boring.{/i}"
    show ed nm with dis
    e "But you never even saw him?"
    show ed n with dis
    m "Learning his name took all five of those years. Nobody gets close to the guy."
    show ed sad at jolt
    e "Ugh, should've rescued you. I could've talked some fucking sense into you. We did jobs for people who asked for our help. Nobody asked you to go after Malphas."
    m "I'm not anymore. We've got a witch to hunt now."
    scene bghl3 with swipe
    "We pause at a small spring. While I refill our water containers, Ed keeps an eye behind us. He scans the treeline, squinting with paranoid scrutiny."
    show ed wat at centere2 with dis
    m "Looking for your boyfriend?"
    show ed scowl at jolt
    e "Eat your own ass, Mylo."
    m "I've tried. Got pretty close once."
    show ed wat with dis
    e "How far behind do you think Loken is?"
    m "Close enough to hear us talk."
    show ed shock at jolt
    e "What?! Really?"
    "He starts frantically eyeing every tree and dark crevice of the woods entangling us, face scrunched up in confusion at the distinct lack of visible hound."
    m "Give up. You won't spot him."
    show ed blush2 with dis
    e "Wild... are all Blackrunners as sneaky as him?"
    m "Most of them. Nitro is incredible at it."
    show ed wat with dis
    e "Who's Nitro?"
    m "You ever heard of the Blind One? That's him."
    show ed smile at jolt
    e "For real? You've met him? What's he like?"
    m "He's a prick."
    show ed wat with dis
    e "Oh... when did you meet him?"
    m "Around the same time I met [mc]. He was with us the first time I left Illayla. But he went off with the Badger of Carmine. They're doing their own thing."
    show ed nm with dis
    e "What thing?"
    show ed n with dis
    m "Nitro wanted to get the Hushed Lands ready for more breaches."
    show ed sad with dis
    e "O- oh. Right. After the Draconi breach."
    "There's a pause."
    m "You still have the nightmares?"
    show ed nm with dis
    e "Duh. You?"
    show ed n with dis
    m "Not really."
    show ed roll at jolt
    e "I know when you're lying, chap. That night fucked us both up, and I just rolled around and burnt my tail. You actually {i}saw{/i} it."
    show ed n with dis
    m "And? It looked like a bunch of bones and vaginas stuck together with duct tape and spit."
    show ed sad with dis
    e "Man, everything should've changed after that day. Really feels like they all just wander around pretending it didn't happen."
    scene bghl4 with swipe
    "The day wears on. The path grows tighter. Ed and I rotate between focused silence and idle chat."
    show ed wat at centere2 with moveinleft
    e "So how come [mc] didn't teach you to be super sneaky like Loken?"
    m "Stealth isn't a word associated with people carrying guns, explosives and magic."
    show ed roll with dis
    e "You guys weren't exactly subtle..."
    show ed n with dis
    m "Don't hate. We got shit done."
    show ed nm with dis
    e "So does Loken."
    show ed n with dis
    m "Yeah, well he's a Blackrunner through and through. [mc] and I were chasing bigger prizes."
    show ed nm with dis
    e "I kind of hoped Loken would walk with us today. I bet he's got so many interesting stories."
    show ed n with dis
    m "He's brooding. [mc] is his adoring little human and he misses him. Just too stubborn to admit it."
    show ed roll at jolt
    e "You've got that in common."
    show ed n with dis
    m "Whatever. Going after [mc] means admitting that he broke Loken's trust, and he isn't willing to face facts: [mc] abandoned us."
    show ed nm with dis
    e "Won't be that simple, mate. He wouldn't have been gone this long without a good reason. Him and Loken were super tight."
    show ed wat with dis
    m "I doubt [mc] is still tight after-"
    show ed roll at jolt
    e "Shut up."
    show ed nm with dis
    e "[mc] went out there to cure the Affliction. Like, {i}literally{/i} save Illayla from extinction. Loken knows that. He'll understand."
    show ed wat with dis
    m "Trusting [mc] is the worst thing you could ever do. Loken made the first mistake a growing boy learns – never stick your dick in crazy."
    show ed roll with dis
    e "You just don't understand how trust works, mate."
    show ed angry with dis
    m "Not at all. I trust {i}you{/i}, but we grew up together. They just roll around in each other's spunk and call it love."
    show ed roll with dis
    e "Not all relationships are about spunk, you numpty."
    show ed blush with dis
    m "You {b}did{/b} cum in my mouth once."
    show ed roll at jolt
    e "{size=18}I'm so glad I never joined a Troupe...{/size}"
    show ed n with dis
    "..."
    show ed smile at jolt
    e "Who'd win in a fight? Me, or you?"
    m "Ehh... in a straight up fistfight? You. Although I think it'd be like two hummingbirds having a slap-fight."
    show ed nm with dis
    e "Hm. Good point."
    show ed n with dis
    "..."
    show ed smile at jolt
    e "Who was the better team? You and me, or you and [mc]?"
    show ed n with dis
    m "The fuck kind of question is that? Are you itching for an {i}actual{/i} fight?"
    show ed smile with dis
    e "I'm just curious."
    show ed n with dis
    m "Eh. The jobs you and I did were more fun. It was pleasure. [mc] was-... more business."
    show ed nm with dis
    e "Any good stories?"
    show ed n with dis
    m "Oh, the otter wants story time, does he? You know most of them already."
    show ed nm with dis
    e "{i}Most.{/i} You spared me the ones that'd make my brain melt, or whatever. Tell me one of those."
    show ed n with dis
    m "You {b}are{/b} a curious otter today."
    show ed nm with dis
    e "If [mc] is our mark, I need to know about him. I've never seen him using witchcraft. Only heard about it."
    show ed n with dis
    m "[mc] story, huh? I got captured by Sugercooks once."
    show ed wat with dis
    e "For real? {i}You?{/i}"
    m "Give me a break, I wasn't always a martial exemplar. I got in over my head."
    show ed n with dis
    m "[mc] had been fiddling with some notes on his dad's old tablet. It pointed to a location – some run-down ExoTech databank near Devil's Crag."
    m "Couldn't see much from the outside, so I volunteered to go in first and scout it out."
    show ed nm with dis
    e "Find anything?"
    show ed n with dis
    m "About twelve Ashlanders cooking Dawnsugar. I just started blasting. Didn't go too well."
    show ed scowl at jolt
    e "Idiot. You could've been killed."
    m "I'm a tiger with a nice ass. I can fuck my way out of any problem."
    show ed nm with dis
    e "How'd you get out of that?"
    show ed n with dis
    m "I'd never been tortured before. Not sure if I just have a high pain threshold or they were just really bad at it."
    show ed shock at jolt
    e "They {i}tortured{/i} you? What the hell for?"
    m "They thought I was a Demon."
    show ed nm with dis
    e "Ah. I can see why they'd think that."
    show ed n with dis
    m "Uh, rude?"
    show ed nm with dis
    e "You have a lot in common with them. People who meet you go insane. And neither of you will just fucking {i}die{/i}."
    show ed n with dis
    m "It was my pistols that freaked them out. Nobody knows what these things are. They assume it's some Demon magic or whatever."
    m "I knew I just had to hold out. [mc] would come bust me out."
    show ed nm with dis
    e "Did he?"
    show ed n with dis
    m "Yeah... never thought I'd feel sorry for the people who'd been pushing nails under my claws moments ago."
    show ed wat with dis
    e "That bad?"
    m "[mc] turned the poor fuckers inside out. Ripped their bones right out of them. Turned one into a steaming blob of bloody flesh. Threw one so hard into a wall he turned into soup."
    show ed shock with dis
    e "Bloody hell, is he {i}always{/i} like that?!"
    m "No, actually. He was-... especially pissed off. That's when he turns cruel."
    show ed wat with dis
    e "Or-... he saw what they'd done to {i}you{/i} and just went all out."
    m "Eh."
    show ed sad with dis
    e "Mate, the rumours following you about weren't bullshit - hurt the child of smoke and flame, and you {i}die.{/i} He was protective."
    show ed n with dis
    m "Too much. Way too much. His temper was-... it even scared {i}me{/i}. And Loken, even if he denies it."
    show ed wat with dis
    e "He wasn't {i}always{/i} angry though?"
    m "No, he-... he just... he's incapable of accepting loss. And tends to make other people's decisions for them."
    show ed nm with dis
    e "Sounds like-"
    show ed blush at jolt
    m "Don't fucking say it."
    show ed nm with dis
    e "Alright, mate. Not a word."
    show ed n with dis
    m "Maybe I loved [mc] once. But I always, {b}always{/b}, hated his power. It's wrong. Wicked."
    show ed wat with dis
    e "What, uhm... what did he actually {i}do?{/i} I've never seen him-... casting spells, y'know?"
    m "Well, in a tight moment? He moves things."
    show ed angry with dis
    e "So? I can do that. I have hands."
    show ed blush with dis
    m "With his {i}magic{/i}, you daft bastard. It's called telekinesis."
    show ed angry with dis
    e "Who the fuck calls it {i}that?{/i}"
    m "Ugh, [mc] does. He crafted his own type of sorcery. He gives it all stupid Old Knowledge-y names."
    show ed roll with dis
    e "That's dumb."
    show ed n with dis
    m "Don't get me started. It's a fancy word for tearing people into chunks, or lobbing heavy stuff at them."
    show ed wat with dis
    e "Weird."
    m "A bullet to the head is quicker. Cleaner. Doesn't leave you covered in madness and dark magic."
    m "And that isn't the worst of it. His real hitters are his spells."
    show ed nm with dis
    e "And what do they do?"
    show ed n with dis
    m "Depends on what he's cooked up. He has this one curse that raises your heart rate endlessly. If the mark is weak enough, the heart just straight up splits open."
    show ed wat with dis
    m "I watched him torture someone once. Lanced the air from their lungs, but drip-fed them just enough to stop them passing out. Poor guy was in agony. Kept it up for hours."
    show ed shock at jolt
    e "What the hell?! Why?!"
    show ed wat with dis
    m "They were selling kids off as slaves. Denied everything. [mc] wasn't having any of it."
    m "His worst spell is the blob."
    show ed blush at jolt
    e "The-... {i}blob?{/i}"
    m "Yup. Cellular functions go into overdrive. Hundreds of reactive compounds are metabolised, causing-"
    show ed roll at jolt
    e "I'm not [mc], you pleb. Talk normally."
    show ed wat with dis
    m "Ugh. You turn into a bloody blob of quivering flesh that's sentient and immobile. Terrible combination, by the way."
    show ed blush with dis
    e "So [mc] can do whatever he wants?"
    m "No. There are limits. Hexes, curses, wards, evocations-"
    show ed wat at jolt
    e "Whoa, whoa, slow down! What's the difference?"
    m "Ugh. Hexes affect specific places. Curses affect people or objects. Wards are static or kinetic barriers. Evocations imbue him with power."
    show ed nm with dis
    e "What about his vision? The one that made him leave?"
    show ed n with dis
    m "A type of evocation. A ritual. Basically communion where power or insight is traded for something else."
    show ed nm with dis
    e "Traded for what?"
    show ed n with dis
    m "...Can we just leave it there?"
    show ed scowl at jolt
    e "You're the one who dragged me along to find a witch! Tell me what he can do!"
    show ed wat with dis
    m "All you need to know is he {i}isn't{/i} a god, but he can make you think he is. Each spell is like a different muscle. It takes him time to create and learn them. He doesn't have an ace for every situation."
    show ed nm with dis
    e "You know a lot about his witchcraft considering how much you hate it. How come?"
    show ed n with dis
    m "...What?"
    show ed nm with dis
    e "I said, how come you know so much about his witchcraft?"
    show ed wat with dis
    m "..."
    show ed wat at jolt
    e "Mylo?"
    m "...Wh-what was the question?"
    show ed scowl at jolt
    e "Mate, what-"
    play sound "audio/leaves_rustle.ogg"
    show ed wat at jolt
    "Suddenly, abruptly, something catches my attention. I stop dead, eyes wide."
    m "You hear that? Trees rustling in the wind."
    show ed wat at jolt
    e "But there's no wind..."
    play sound2 "audio/tense_drone.ogg" fadein 10
    m "Exactly."
    show ed blush with dis
    "I draw my pistols, fingers light on the triggers."
    show ed angry with dis
    e "Oh boy... here we go."
    "We turn back-to-back, a well-rehearsed performance, each facing the dark wall of trees pressing in. Behind me, Ed cracks his knuckles."
    show ed shock
    show bghl5
    with swipe
    e "I think it came from that tree..."
    m "It's a {i}forest{/i}, Ed! There're trees everywhere!"
    "Nothing jumps out. It's just us, in the middle of the road."
    e "Demon?"
    m "No. We'd have heard it."
    m "Informed?"
    e "They don't stalk like this."
    e "Bandits?"
    m "Would've shot by now."
    "We make a full turn, eyes sweeping, but the woods give us nothing."
    e "Wild animal."
    m "Something big."
    e "Dire wolves."
    m "Could be a pack. Or it's-"
    play sound "audio/boom5.ogg"
    pause .7
    hide bghl5
    stop sound2
    play sound3 "audio/drums.ogg"
    stop background fadeout 2
    play sound4 "audio/bear_attack.ogg"
    camera at weak_pant_idle(bob=9, pant=2.5, base_zoom=1.07)
    show image "images/fx/red.webp" as red:
        alpha 0
        linear .1 alpha .8
        linear .3 alpha 0
    m "{b}Bear!{/b}" with hpunch
    hide ed with dis
    "The beast explodes from the treeline—huge, roaring, spit flinging from its jaws."
    play sound "audio/mylo_shot2.ogg"
    pause .3
    show image "images/fx/pain.webp" as pain:
        alpha .3
        linear .5 alpha .1
        linear .5 alpha .3
        repeat
    with dis
    "I fire, but it bats me aside like a toy. Pain bursts up my ribs, and my pistols scatter into the dirt." with hpunch
    show edf snarl:
        subpixel True
        xanchor 0.5
        yanchor 0.5
        xalign -1.65
        yalign 0.13
        zoom 1.15
    "The bear rears on its hind legs, towering over me, bellowing pure rage. It swings."
    play sound "audio/ed_punch_ch1.ogg"
    pause .4
    show edf snarl at centere2 with moveff
    "But Ed lunges in, catching the beast's open jaws with his hands. The two collide, raw strength meeting rawer fury." with hpunch
    show edf shout at jolt
    e "{i}Arrgh!{/i} {b}Mylo! Shoot it!{/b}" with hpunch
    show edf snarl with dis
    "I roll, gasping, searching for metal in the dust - but white pain claws up my side. I snarl in agony, ribs burning. Both pistols are out of reach."
    show edf snarl at jolt
    "The bear steadily pushes Ed back, his feet raking the dirt. He strains, teeth bared, barely keeping those snapping jaws away."
    play sound "audio/ed_punch_ch1.ogg"
    pause .5
    hide edf with dis
    "With a roar, Ed slams his shoulder into its chest. They crash to the ground in a storm of fur and fury." with hpunch
    "I manage to drag myself upright, hand clutched at my side. The creature turns on me."
    show ed shock at centere2 with moveinleft
    e "Make yourself big!"
    m "What?!" with hpunch
    show ed shout at jolt
    e "It'll scare it off!" with hpunch
    show ed wat with dis
    m "Are you high or something?!"
    show ed shock at jolt
    "The bear advances, every step a thunderclap of hunger and hate. There's no thought or mercy behind those snarls. Just instinct and madness."
    play sound "audio/ed_punch_ch1.ogg"
    pause .5
    hide ed
    show edf snarl at centere2
    "Ed, fist cocked, smashes his fist into its jaw. The blow lands with a crack that echoes through the trees. The bear reels, losing its footing as it howls and thrashes." with hpunch
    "With the beast staggered, I spot one pistol glinting in the dirt. I dive, grab and spin."
    show edf shock at jolt
    m "Ed, move!" with hpunch
    hide edf with moveoutleft
    "He ducks aside. I level the barrel-"
    play sound "audio/mylo_shot3.ogg"
    pause .2
    play sound2 "audio/birds_scatter.ogg" noloop
    pause .25
    stop sound3
    stop sound4
    hide pain
    show image "images/fx/red.webp":
        alpha 0
        linear .1 alpha .8
        linear .3 alpha 0
    camera
    play background "audio/outdoor_atmos.ogg"
    "-but a white-furred hand closes over it, jerking the muzzle skyward. The shot goes wide." with hpunch
    show loken scowl at centerl2 with moveinleft
    l "Stop."
    "Loken stands beside me. His eyes fix on mine. There's no anger there, and no fear. Only stillness."
    "I blink, half-stunned. He steps past me and into the bear's path, unarmed and unhurried. Ed backs away, wide-eyed."
    play sound "audio/bear_roar.ogg"
    "The bear turns its fury toward Loken, roaring loud enough to shake leaves from the branches."
    "{i}He's dead. He's fucking dead, and I'm going to have to explain this shit to [mc].{/i}"
    show loken n with dis
    "But Loken doesn't square up. He doesn't posture or threaten. He simply raises a hand, palm open, as calm as moonlight."
    hide loken with dis
    play sound "audio/bear_roar2.ogg"
    "The bear halts mid-snarl, uncertain. Its challenging growls simmer into questioning rumbles."
    l "Shh."
    "Loken kneels, lowering himself until his eyes meet the beast's. His voice is barely above a whisper."
    l "Mother bear."
    "The words roll through the clearing like a healing balm. The animal hesitates, its chest heaving. The rage bleeds out of it – snarl softening, breath slowing, shoulders lowering."
    show ed shock at lefte1
    show mylo shock at righte1
    with moveinleft
    "Ed and I are relegated to astonished observers, watching the two build an impossible trust – something ancient and wild that we're too young and stupid to understand."
    "Minutes pass. Then, slowly, it leans forward, pressing its muzzle to his open hand. The change is instant. Wrath melts to weariness."
    "Loken closes his eyes and rests his forehead against the bear's. The woods exhale with him."
    l "You are hungry, mother bear."
    play sound "audio/bear_roar2.ogg"
    "The creature gives a low chuff – mournful and utterly spent."
    l "You have young to feed."
    "He rises, and the bear follows, enormous and strangely gentle beside him."
    l "Come, mother bear. We will hunt together."
    show mylo angry at jolt
    show ed blush with dis
    "He turns, giving Ed and me single glance. I look back, unable to read a single thing from his eyes. Is he angry at us? Trying to teach us something? I can't tell."
    "I can never tell with him."
    "Loken stalks off into the trees with the bear at his side."
    show mylo wat at jolt
    show ed wat at jolt
    "We're left alone in stunned, guilty silence. The woods turn their backs to us, and the path ahead stands empty."
    show ed blush2 at jolt
    e "Bloody hell..."
    show mylo sad at jolt
    m "Yup..."
    show ed blush at jolt
    e "Did you-... {i}know{/i} he can talk to bears?"
    show mylo roll at jolt
    m "He doesn't {i}talk{/i} to bears. He's-... pfft."
    hide mylo
    hide ed
    with dis
    "I holster my pistol, stooping down to collect the other one with a grunt of pain. I grasp my side."
    show ed nm at centere2 with dis
    e "Are you hurt?"
    show ed n with dis
    m "I'll live. You?"
    show ed blush2 with dis
    e "Little sore. Think I'm gonna' feel that tomorrow."
    show ed blush with dis
    m "Gods, Ed..."
    m "You... you just {b}punched{/b} a {b}bear{/b} in the {b}face{/b}..."
    show ed smile at jolt
    e "I-... I did, didn't I?"
    show ed grin at jolt
    "The tension slowly breaks. We both start laughing together."
    m "You punched... a grizzly bear... {b}to the ground.{/b}"
    show ed smile with dis
    e "Still got it."
    show ed wat with dis
    m "{i}Make yourself big?{/i} Where did you learn survival tips? An Indulgence?"
    show ed blush2 with dis
    e "A shaman said it to me once."
    m "I don't think she liked you."
    show ed n with dis
    "Ed flexes his knuckles painfully. I stretch to my full height, arching my spine back and gritting my teeth through the pain."
    show ed sad with dis
    e "Mate, I feel like a right piece of shit now."
    m "For what?"
    show ed sad at jolt
    e "Hurting it."
    m "It was trying to {i}eat{/i} us, Ed."
    show ed sad at jolt
    e "Yeah, but you heard Loken. It has hungry cubs."
    show ed blush with dis
    m "Ohhh, my bad. We should've presented our tight asses on a silver platter to its mewling spawn."
    show ed blush2 with dis
    m "C'mon. Let's keep moving. We're not far from a safe spot to hunker down for the night."
    show ed sad with dis
    "Ed gazes forlornly into the woods where Loken and the bear disappeared together."
    show ed nm with dis
    e "Will he be able to find us?"
    show ed n with dis
    m "It's Loken. Of course he will."
    show ed wat with dis
    m "Great. Now the dog's off playing mummy bear. We should've just put the thing down after he tamed it."
    show ed scowl at jolt
    e "Mate..."
    m "What?!"
    show ed scowl at jolt
    e "Could you {b}be{/b} any more of an asshole?"
    m "We've got an important job to do and he's part of it. We don't need these bullshit distractions."
    show ed angry with dis
    e "There's always a choice. Easier doesn't make it {i}right{/i}."
    m "Whatever. Let's move."
    show ed scowl at jolt
    e "Sometimes I really {i}could{/i} punch you."
    m "You'll thank me."
    show ed angry with dis
    e "I'll never thank you for being a jerk."
    show ed blush at jolt
    "I turn to him, scowling, struck by a pang of annoyance."
    m "You know what this job we're doing is, right? It's not some damsel in distress or a dumb prick deep in Ashlander debts."
    show ed wat with dis
    m "This is {i}[mc]{/i}. You get weepy where he's concerned? He wins. Every time."
    show ed sad with dis
    e "Callous isn't you, mate. I know you better."
    m "And I know [mc] better."
    show ed angry with dis
    e "This is a rescue mission, Mylo. Not a hit job."
    m "I know that! I mean-... not a fight. Just-..."
    show ed wat with dis
    m "Just brace yourself."
    show ed sad with dis
    e "Ugh. I know you're scared of confronting [mc]. But-"
    m "I'm not scared of-"
    show ed roll at jolt
    e "Shut the fuck up."
    show ed nm with dis
    e "Where [mc] is concerned, I'll take your lead, okay?"
    show ed scowl with dis
    e "But between what's {i}easy{/i} and what's {i}right?{/i} I'll always fight you on that."
    show ed angry with dis
    e "So don't play the 'jerk' act on me. It's not gonna' work."
    m "Fine. Let's just get going."
    show ed sad with dis
    "Time to move on."
    hide ed with dis
    "Onwards and upwards."
    scene bghl6 with dis_m
    pause 1
    "The Hushed Lands has one defining characteristic that Illayla doesn't have. Every now and then, you'll find Zephyr ruins outside of Blackzones."
    "Small desecrated pockets of former civilisation, rundown and tattered by the centuries. Some of them are occupied by bandits, or settlers. Others, for one reason or another, are avoided by anyone with sense."
    "The one nobody dares go near, though? After three days travelling, that's where we arrive."
    stop background fadeout 6
    play background2 "audio/outdoor_atmos3.ogg" fadein 6
    play sound "audio/scene_trans1.ogg"
    scene bgms1 with dis_m
    pause 3
    m "Empty..."
    l "You were expecting company?"
    m "Haven't come back here in five years. Wasn't sure what to expect."
    show ed wat at righte1
    show loken nm at leftl1
    with dis
    l "Nothing has changed. None will brave entering the Crossroads anymore."
    show loken n
    show ed nm
    with dis
    e "How come?"
    show ed n with dis
    m "These were high-traffic ruins once. A lot of popular routes in the Hushed Lands cut through here, hence the name."
    show loken nm with dis
    l "Many trade routes would pass through the Crossroads. It was once considered safe."
    show loken n with dis
    m "Then along comes [mc], waving his magic cock around. Claims the place for himself. Now it's just like every other Zephyr ruin - total ghost town."
    m "{size=17}{i}Here there be witches...{/i}{/size}"
    show ed wat at jolt
    e "Huh?"
    m "Nothing."
    scene bgms2 with swipe
    "Ed cracks his knuckles, uneasy."
    show ed blush2 at righte1
    show loken n at leftl1
    with dis
    e "I'm getting Blackzone vibes."
    m "[mc] and I lived here for half of my life. The only danger here is us."
    show ed nm with dis
    e "Nah, this place is evil. Got Demons lurking around corners. Calling it now."
    show loken scowlm
    show ed wat
    with dis
    l "Edias. The Blackzones are not evil. They simply exist as they are."
    show loken wat with dis
    m "See? I'm not an asshole. I'm just {i}existing as I am.{/i}"
    show loken roll at jolt
    show ed n with dis
    m "Back before the Cascade, this was a cute little village called Maplestead."
    show ed wat with dis
    e "How'd you know that?"
    show loken n with dis
    m "Zephyr history is a cakewalk when you can read their languages. A lot of humans lived here. More than average, at least."
    show ed sad with dis
    e "Man, they just walked around like everyone else. Now they're all gone. It's messed up."
    show loken nm with dis
    l "This was before the rise of the clans. Humans and bipeds lived together, but there were differences. They would use different languages. They would trade at different stores. There were many more bipeds than there were humans."
    show ed sad at jolt
    show loken n with dis
    e "Until we killed them all..."
    m "Demons were using human souls as their personal fuck puppets. Not like there was another solution at the time."
    show ed nm with dis
    e "Didn't their witchcraft protect them?"
    show ed n with dis
    m "They didn't have witchcraft until [mc] figured it out."
    m "Speaking of which..."
    scene bgms3 with swipe
    m "See those markings?"
    e "Yeah? What are they?"
    m "Concealed spells. [mc] scrawls his glyphs onto surfaces, then covers them up with paint or random scribbles to keep them disguised."
    l "You must be wary around this artwork. It may be nothing. It may be hidden power."
    m "The Crossroads is covered in them. End to end. It's one of [mc]'s biggest hexes."
    m "You enter the perimeter? [mc] has front-row seats to your mind: back-to-back hallucinations, until you're a shivering paranoid mess quietly shitting yourself on the floor."
    l "He has his own ways of protecting the people and places he cares about."
    e "Uh... am I gonna' start seeing things too?"
    m "Can you taste your thoughts right now?"
    e "No?"
    m "Then you're fine. They only work when [mc] is close enough."
    l "Explain."
    m "Every localised spell needs a power source. In most cases, that's [mc] himself. If he moves too far away, they stop working."
    e "Ah, so we're safe."
    l "Yes, but this is also meaning that [mc] is not here."
    m "He's out there somewhere. {i}Existing as he is.{/i}"
    scene bgms2 with swipe
    "I lead the way through the hollow streets. Desolation doesn't ensure safety - we're all on edge."
    show ed nm at righte1
    show loken n at leftl1
    with dis
    e "Maybe [mc] is still close by. How much range does he have?"
    show ed n with dis
    m "It was just a couple of leagues at first, but he got more powerful with practice. By the end, he could curse someone from the other side of Illayla – as long as he had something of theirs on hand."
    show ed wat
    show loken wat
    with dis
    m "Don't ever let [mc] get hold of a strand of your fur. You might wake up with your asshole turned into a mouth that passive-aggressively narrates your life."
    show ed roll at jolt
    e "Shut up. That's not a real thing."
    show ed n
    show loken scowl
    with dis
    m "Pfft. He never listened to spell ideas."
    show loken scowlm with dis
    l "Mylo. You assured us that you could find [mc], but he is not here."
    show loken scowl with dis
    m "Unclench your hole, fuck-puppy. I said I'd find his trail."
    show loken scowlm with dis
    l "You also claimed this 'secret project' of yours would be important."
    show loken scowl with dis
    m "It's all waiting for us. You'll see."
    show ed wat with dis
    e "Uh huh. So where's this-... house of guts and granite or whatever it was?"
    show ed n with dis
    m "{i}Blood and marble{/i}, you tool. It's close."
    show ed angry with dis
    e "Well why the name? {i}Blood and marble.{/i} I mean, I can tell [mc] named it."
    m "What, you think I can't do weird, abstract names?"
    show ed roll at jolt
    e "You'd have called it the house of tits and bums or something."
    show ed angry with dis
    m "I mean, you're not wrong. [mc] thought a freaky, weird-ass name would scare people off."
    show loken n
    show ed wat
    with dis
    "Right on time, we arrive at a T-junction in the path. A rusted road sign hangs at a crooked angle, its edges frayed and discoloured."
    show ed wat at jolt
    e "What's it say?"
    m "Marble Avenue. This is it."
    scene bgms4 with swipe
    "Ed looks at the house, baffled, then to me, then back at the house."
    show ed wat at centere2 with dis
    e "This was your hideout? {i}This?{/i}"
    m "Don't hate. It has power. And at least there aren't any flowers on it."
    show ed scowl at jolt
    e "Fuck you. I like flowers. They're pretty."
    show ed n with dis
    "He strolls over to the blacked-out windows, trying to peer inside."
    show ed nm with dis
    e "Don't look like much."
    show ed n with dis
    m "Careful. It's booby-trapped."
    show ed shock at jolt
    e "Shit, really?"
    m "No."
    show ed scowl at jolt
    e "Dick."
    m "Just existing as I am."
    show ed scowl at righte1
    show loken n at leftl1
    with dis
    "Loken pushes at the door, but it thumps in refusal and doesn't budge. A rusted padlock with an old combination code is clamped around the handle and the doorframe."
    show ed n
    show loken nm
    with dis
    l "Mylo. You are knowing the number pattern needed to get inside?"
    show loken n with dis
    m "Yeah. Unless [mc] changed it while I was gone."
    "I shimmy him out of the way, wrestling with the dial as I try to recall the code."
    show ed nm with dis
    e "Alright, the 'marble' part of the name I get, but why 'blood'?"
    show loken sad
    show ed n
    with dis
    "Loken grumbles thoughtfully, turning his gaze to the overgrown porch."
    show loken sad at jolt
    l "A murder was committed where we are standing."
    show ed wat with dis
    m "The most important murder in history."
    show ed nm with dis
    e "Who got hit?"
    show ed n with dis
    m "[mc]."
    show ed wat at jolt
    e "...Eh? Is that a riddle or something?"
    m "They dragged him out, beat him half to death then burned him alive."
    show ed blush at jolt
    e "Whoa, whoa. This-... this was [mc]'s home...?"
    show loken scowlm with dis
    l "Yes. Before the Cascade had ended."
    show loken scowl
    show ed wat
    with dis
    m "He lived here with his sister. His step-brother too. And his father, Wyatt... though he wasn't exactly in much. [mc] pretty much looked after the place himself."
    show ed wat with dis
    e "I thought he couldn't remember anything from the Cascade?"
    m "His father left notes. One of them had this address. When we got here, [mc] recognised it for what it was."
    show ed sad with dis
    e "Ah... so why'd they do it? Why kill him?"
    show loken sad with dis
    l "Many lies were told during the Cascade. None knew what was true. Fear gives way to hatred. This leads to violence."
    m "Tell a bunch of terrified people that humans are behind the end of the world? They get paranoid ideas. You can't think straight when you're starving and your world is flooded with Demonic madness."
    show ed wat with dis
    e "How the hell did [mc] survive...?"
    m "He never really figured that out. Had something to do with his father."
    show loken scowl at jolt
    l "Mm."
    show ed nm with dis
    e "Must've been some kind of magic. He doesn't look like a guy someone set on fire."
    show ed n with dis
    m "Yeah. One mystery I'd love to solve."
    show ed nm with dis
    e "What happened to his sister? And his half-brother?"
    show ed n with dis
    m "He never saw them again."
    show loken sad
    show ed sad
    with dis
    l "Mm. This pains him."
    e "Yeah. Too bad."
    play sound "audio/door_click.ogg"
    m "Door's open. In we go."
    play sound "audio/door1.ogg"
    scene bgbam2 with swipe
    "It's musty inside. Damp, neglected and faded from time."
    "Rubbish and broken furniture sits in organised piles, giving ingress to the narrow corridors and tight, compacted rooms."
    "It's full of junk. Mountains of Salvage, rescued treasures from the Blackzone and the bones of 'projects' either completed or abandoned."
    "There are various attempts to map out the Hushed Lands on the walls. A few rooms are turned into laboratories where [mc] and I meticulously studied rare elements, secrets or enormous prototype weapons too ambitious to ever work."
    "We'd wanted to achieve something here. Anything. Cure the Affliction. Save humanity. Create Demon-destroying weapons. Study Ascendancy."
    "We made progress in some places. Hit dead ends in others."
    "But then it all ended, five years ago. Everything here served no purpose after that save for gathering dust."
    show ed wat at righte1
    show loken scowl at leftl1
    with dis
    l "Hmm. [mc] is not here."
    show ed wat at jolt
    e "Could've come by before he left, though?"
    m "Did you really think he'd just be sitting around jerking off here for five years?"
    show ed angry with dis
    e "I can imagine {i}you{/i} doing that."
    m "Don't tempt me. Grab whatever you can that'll be useful. I gotta' get some stuff before we move out."
    show loken nm
    show ed n
    with dis
    l "Okay. I will replenish our provisions."
    show loken scowlm with dis
    l "Be swift. I am wanting to see this 'big project' of yours."
    hide loken with moveoutleft
    show ed nm with dis
    e "I'll have a look around. Kinda' curious to see what you guys got up to."
    show ed n with dis
    m "Don't touch anything that looks like a kid's drawing. It's probably a rune."
    hide ed with moveoutright
    "Ed stalks off into one of the other rooms, curiously poking and prodding anything that looks remotely out of place."
    scene bgbam3 with swipe
    "I find Loken in the next room, brooding over the furniture."
    show loken nm at centerl2 with dis
    l "The Zephyr would call this room a 'living room'."
    show loken n with dis
    m "Ironic."
    "It's the only part of the ramshackle home that remotely resembles its own former self, before the Cascade, when an 'actual' family lived here with some semblance of contentment."
    "Two moth-eaten sofas face one another with a knee-high table between them. Empty bottles and cooking equipment sit exactly where I remember it all being before."
    "Under our feet, a stale rug the colour of curdled milk softens our footsteps."
    m "This is where [mc] and I chilled out in the evenings. Drank ale, took the piss out of each other. He liked this room."
    show loken sad with dis
    l "Hm."
    m "What's got you all weepy?"
    show loken sad at jolt
    l "The same rage that pains [mc] also pains me."
    show loken nm with dis
    l "It was a cruel fate that humanity suffered. To face death is one matter. To be forgotten is another."
    show loken n with dis
    m "[mc] always said you only really die the last time anyone says your name."
    show loken scowlm with dis
    l "I do not believe this. What is perceived does not exist simply because it is so."
    show loken nm with dis
    l "There is much we do not see, and yet it lives."
    show loken n with dis
    m "Tell that to the clans."
    "Loken inspects the shelf by the wall. There, several things have been placed neatly on display – old, restored items from a different time."
    "There's a child's drawing, centuries old, just about legible as two people sitting in a space rocket and flying into the sky."
    "Next to it, an old coffee mug, the handle broken. There's a message on the side, written in [mc]'s human tongue – it says 'fuck off, it's coffee time'. I never got the joke."
    "Then, in the middle, a framed photograph. Worn, drained of colour but just about decipherable."
    "Loken picks the photo frame up, staring darkly at it with a ponderous rumble of his chest."
    show loken nm with dis
    l "He did not take this with him. It is surprising."
    show loken n with dis
    m "If he was planning anything dangerous, he'd never risk it."
    "The photo is of a much younger [mc], embracing a small human girl around the shoulders. Both are smiling."
    show loken sad with dis
    l "It is good that you were here when [mc] found this place. It was a painful time for him."
    m "Eh. He was a bit mopey for a couple days. Then he started pulling it apart to make it a base."
    show loken nm with dis
    l "He was wanting to reclaim a part of himself. And he wished to make it safe again, for you. He chose you as his new family."
    show loken n with dis
    m "I never {i}asked.{/i}"
    show loken nm with dis
    l "And you would never have needed to."
    show loken n with dis
    m "Everything he did had a reason. Sentiment was never it."
    show loken scowlm with dis
    l "You are wrong about this."
    show loken wat with dis
    m "I knew him better than you."
    show loken nm with dis
    l "Perhaps, in some ways."
    show loken n with dis
    "I lazily grab one of the empty bottles and sniff it. Still reeks of our terrible home-brewed booze."
    m "I'm gonna' go grab some stuff. Make yourself at home."
    hide loken with dis
    "I leave Loken to himself as I give a mock salute, then scamper off to find Ed."
    scene bgbam4 with swipe
    "He's in one of the smaller rooms, staring in awe at the neglected table of disassembled scrap, ramshackle creations and foul-smelling chemicals."
    show ed wat at centere2 with moveinleft
    e "Was this your workshop?"
    m "How can you tell?"
    show ed roll at jolt
    e "Cos it's a fuckin' disgrace, mate."
    show ed n with dis
    m "Just existing as I am."
    "I step over to my old workbench, neglected by five years of absence and caked with dirt. I blow the worst of it free, misting the air with a haze of dust."
    "The table is an absolute clusterfuck of scrap, disassembled Salvage and electronic parts. Pots of my old chemical mixes are stacked arbitrarily by the edges."
    "On the side, unfinished projects or failed creations sit discarded."
    show ed wat with dis
    m "It's been a while."
    "I pick up one of the devices – an attempt at a remotely detonated cluster munition. I could never get the wireless receiver to work."
    show ed wat at jolt
    e "You alright, chap?"
    m "Huh?"
    show ed nm with dis
    e "You look zoned out."
    show ed n with dis
    m "A lot of memories on this table."
    show ed nm with dis
    e "Good memories?"
    show ed n with dis
    m "At the time. Say what you want about [mc], but he never held me back. He always pushed me to build bigger. Think deeper."
    show ed roll at jolt
    e "As if you needed any more encouragement."
    show ed n with dis
    m "I'd say 'Can't do the thing'. He'd say 'What do you need to make it work?'. Then we'd go out and get it."
    m "Then, when it was done, he'd say 'Is that all you got? Do more.' Heh."
    show ed smile with dis
    e "Sounds like good memories to me, chap."
    m "Hm."
    show ed n with dis
    "I plonk the unfinished grenade back on the table with a thump."
    m "We're witch hunters now. We need the right gear for this job."
    show ed wat with dis
    e "What did you have in mind?"
    m "Squirrels hide nuts in the winter. I have my own stash."
    m "See that bookshelf? Give me a hand moving it."
    show ed wat at jolt
    play sound "audio/floor_scrape.ogg"
    "Ed complies with a curious head-tilt. He takes one end, I take the other. Together, we shunt the thing aside."
    show ed shock with dis
    "When Ed sees what's stashed away in the wall behind it, his jaw drops."
    show ed shock at jolt
    e "Bloody hell..."
    "The hidden space is a sharp contrast to the messy desk. Everything in here is ordered, packaged and {i}begging{/i} to be used and abused."
    m "[mc] doesn't know about this."
    show ed wat with dis
    e "How come?"
    "Avoiding the question, I reach in and grab something set aside from the mountains of self-made gadgets and tools."
    m "Ahh. I forgot how gorgeous this thing was."
    show ed blush with dis
    "Ed stares with cautious concern as I pull the weapon free."
    show ed shock at jolt
    e "Mate, it's huge! What is that? Like a-... big revolver?"
    m "Shotgun. Based it off Zephyr designs. Double-barrel, sawn-off, reinforced with scavenged rebar along the stock."
    show ed wat with dis
    "Smirking murderously, I straighten my arm and aim the thing one-handed, left eye closed with the other locked down the barrel."
    m "Trigger assembly from a gutted revolver. Barrel casings are cut-down plumbing pipes."
    show ed angry at jolt
    m "Don't give me that look - they're pressure-tested. Probably."
    show ed wat with dis
    "With a {i}thunk{/i}, I flip the hopper open. Two shells sit inside. Grinning ear-to-ear, I fish one out and hold it out to Ed."
    show ed nm with dis
    e "These are the slugs?"
    show ed n with dis
    m "Brass casings hammered out of old bullet jackets. Packed with ground-up scrap - screws, nails, ball bearings, even some glass shards. Powder's homemade too. Don't ask what I used. You'll cry."
    show ed nm with dis
    e "And you never tested it?"
    show ed n with dis
    m "Fired it once. Out in the wilds, back there. Couldn't justify the noise after that. But it works. Short, brutal, no bullshit."
    show ed wat with dis
    "I give Ed a hopeful look as he inspects the shells."
    m "Think you could make more?"
    show ed nm with dis
    e "More slugs? Eh."
    show ed n with dis
    "He holds it up to his eye, spinning it between his thumb and finger."
    show ed nm with dis
    e "Nothing complicated about it. If you can get the powder, I could whip up some proper ones. With the right forge."
    show ed n with dis
    m "You're the best."
    "I drag the makeshift holster from the table and fasten it around my back – a crude thing stretched from a crossbow sling. The shotgun sits snugly against my shoulder blades."
    show ed roll at jolt
    e "Aren't two pistols enough for you?"
    show ed n with dis
    m "The biscuit can always get soggier."
    show ed wat with dis
    "I grab an old backpack from the hidey-hole and thrust it into Ed's hands. He wears his usual 'I think I'm in danger' expression as I start filling the pack up."
    m "Fuse bomb."
    show ed wat at jolt
    e "It's a glass jar..."
    m "Packed with shrapnel and homemade powder."
    show ed angry with dis
    e "You gotta' start using proper fuses, man."
    m "It's a cut-down rope dipped in pitch. Don't hate. It's safer."
    show ed roll at jolt
    e "You and I have very different ideas of 'safe'."
    show ed n with dis
    "I grab the next 'package', placing it in the pack."
    show ed wat at jolt
    e "The hell is that?"
    m "Zephyr camera flash with extra capacitors and magnesium scrap. Look away unless you want your retinas burned out."
    show ed roll with dis
    e "How do you come up with this stuff?"
    show ed n with dis
    m "Years of practice. Here, next one. Recognise it?"
    show ed nm with dis
    e "Yeah, of course. Blinder. Traditional Blackrunner stuff."
    show ed n with dis
    m "This one's got extra spice. The smoke isn't {i}technically{/i} lethal, so long as you don't breathe it in."
    show ed angry with dis
    e "Reassuring."
    show ed n with dis
    m "You're an otter. You can hold your breath for-... what, three minutes, you said?"
    show ed smile at jolt
    e "Five on a good day."
    show ed n with dis
    m "Your head game must be insane. Couple more to come."
    show ed shock at jolt
    e "Bloody hell, what the fuck is {b}that?!{/b}"
    m "Don't worry. Gas cannisters empty. Just point and hope your fur doesn't get burnt off. Small but powerful."
    show ed shout at jolt
    e "It makes {b}{i}fire?!{/i}{/b} Are you nuts?!"
    show ed scowl with dis
    m "It was [mc]'s idea."
    show ed angry with dis
    e "You can't blame him for everything."
    m "Pfft. It still needs work. I can only use it once. The nozzle melts after a few seconds."
    show ed roll at jolt
    e "A weapon that breaks after one use isn't much good, mate."
    show ed angry with dis
    m "What's a grenade, then? See, I just destroyed your entire argument."
    m "Here, you'll like this next one. Non-lethal."
    show ed roll at jolt
    e "I didn't think you knew what 'non-lethal' meant."
    show ed n with dis
    m "Bolas launcher. Fires a seven-foot cord. Fishhooks on either side."
    show ed wat with dis
    e "Gods, you've been busy. It's a lot of firepower, mate. You've had all this stuff just sitting here for five years?"
    m "Yeah. Didn't need it until now. Pistols do most of the heavy lifting."
    show ed nm with dis
    e "You went to war against entire Ashlander gangs and didn't think any of this would be useful?"
    show ed n with dis
    m "I didn't store all this away for that."
    show ed nm with dis
    e "So what's it for?"
    show ed wat with dis
    "..."
    m "Towards the end, I just-... wanted a few countermeasures like these in place. In case he ever-... y'know... turned on me."
    show ed blush with dis
    e "Why-... why would he-"
    m "Power does things to people, okay? I see his 'gifts' for what they are now - wicked, cruel and wrong in every way. I just-... pictured him losing control some day."
    show ed wat with dis
    m "Hell, maybe that's what happened to him out there. Maybe that's what we're walking into."
    m "I'd rather even the odds. It's the only way to be sure."
    show ed sad with dis
    "..."
    "Ed slings the backpack over his shoulder, then grips my shoulder with an assuring squeeze that only he is capable of giving me."
    show ed sad at jolt
    e "I know you don't wanna' hear this, but he loves you, mate. There's no way he'll ever hurt you. In fact, he'll go through hell to keep you safe."
    show ed nm with dis
    e "Five years is a long time, but... whatever happened between you guys, that stuff doesn't change."
    show ed n with dis
    m "Tch."
    m "I need to head upstairs."
    show ed nm with dis
    e "Oh yeah? What's up there?"
    show ed n with dis
    m "[mc]'s room. There's something I gotta' check before we move out."
    show ed wat with dis
    e "Ohh. Do you, uhh... do you want company?"
    show ed n with dis
    m "No. Better you stay out of it. Don't want his rot getting all over you."
    show ed nm with dis
    e "Okay mate, but I'll be close by, yeah?"
    show ed n with dis
    m "Do me a favour and make sure Loken doesn't hump the sofa where [mc] sat. Wouldn't put it past him to huff his human's ass-dent."
    show ed roll at jolt
    "I leave Ed to shudder with that deep romantic image as I shove the door to the stairs open and stomp upstairs."
    play sound3 "audio/heartbeat1.ogg" fadein 8
    scene bgbam5 with swipe
    "{i}I should've asked him to come with me.{/i}"
    "I got this far by blindly rampaging to the finish line with no thought of the consequences."
    "But now jokes can't hide it. Silence can't mask it. This {i}hurts.{/i} And no amount of violence or fire has helped."
    scene bgbam6 with dis_m
    play sound2 "audio/drone1.ogg" fadein 8
    "I stop outside the door. My heart thumps, my fingers twitching around my pistols as if they'd make any difference at all."
    "He isn't in there. It's stupid. I'm being stupid. Fuck-headed, dumb stupid kid."
    "It's his fault. It's all his fucking fault."
    "The door sticks when I push it open. Always did. I remember [mc] saying it was warded, as if the warped wood wasn't just swollen from the damp."
    "Even his lies felt like hexes."
    play sound "audio/door_creak.ogg"
    scene bgbam1 with dis_m
    pause 3
    "The study hasn't changed in five years. Runes are scrawled across the plastered walls in soot and ash. Chalk shapes curl across the floor, some rubbed out, others reinforced with whatever hell he bled onto them."
    "It reeks of ozone, as though lightning had ripped through here and the air still hasn't recovered."
    "I spent so many nights in this room. [mc] sat there, hand on his knee, calm as a viper in the sun, talking in the same tone he'd use to describe how to skin a rabbit."
    "And me, listening in awe. Pretending I wasn't watching the edges of reality twitch and burn when he spoke certain words or made certain shapes."
    "His power was never about what he did to people. It was about how he made you believe it was always there, coiled around your throat, even when he was miles away."
    "Even here, now, five years later, I don't feel safe."
    "My pulse is quicker than I'd ever admit. I hate this room. I hate {i}him.{/i}"
    "It's the {i}silence{/i}. His weight hangs in the walls. In the scribbles. In my skull. It creeps into you like a stain. And no number of guns or bombs will ever wash me clean."
    stop sound2 fadeout 8
    "{i}Tch. Snap out of it, you stupid cat. You're better than this. You're above it.{/i}"
    stop sound3 fadeout 8
    "Of all the junk in the room, what I'm looking for sits atop a crumbling desk set aside in one corner of the room."
    "An old Zephyr computer – rebuilt and repaired by [mc], with some help from yours truly. He used it to write up and store all of his research."
    "I've never snooped through it. Been tempted a few times, but I was always a little scared of what I'd discover."
    "Now, though? Fuck [mc], and fuck his privacy."
    scene bgblack with dissolve
    pause 1
    play background "audio/crt/buzz.ogg"
    play sound3 "audio/crt/crt_start.ogg" noloop
    play sound "audio/crt/static2.ogg"
    show start_flicker with hpunch
    show crt_flicker
    show crt_noise onlayer front
    show exo_crt at crt(x=0.6, y=0.5, step=0.012), crtf
    pause 2
    "Ahh, ExoTech. {i}For tomorrow. For you.{/i} {w}What a bunch of pricks."
    window hide
    play sound2 "audio/crt/glitch1.ogg" noloop
    show start_flicker
    hide exo_crt
    pause 1
    play sound "audio/crt/text1.ogg"
    pause 0.1
    show crt1 at crt(x=0.6, y=0.5, step=0.012), crtf with wiperight
    pause .5
    play sound "audio/crt/text1.ogg"
    show crt2 at crt(x=0.6, y=0.5, step=0.012), crtf with wipef
    play sound "audio/crt/text1.ogg"
    show crt3 at crt(x=0.6, y=0.5, step=0.012), crtf with wipef
    play sound "audio/crt/text1.ogg"
    show crt4 at crt(x=0.6, y=0.5, step=0.012), crtf with wipef
    play sound "audio/crt/text1.ogg"
    show crt5 at crt(x=0.6, y=0.5, step=0.012), crtf with wipef
    pause .5
    play sound "audio/crt/text1.ogg"
    show crt6 at crt(x=0.6, y=0.5, step=0.012), crtf with wipef
    pause .3
    play sound2 "audio/crt/beep.ogg" noloop
    window auto
    "He must've left something {i}useful{/i} on here. Some kind of clue as to where he want."
    window hide
    play sound2 "audio/crt/glitch2.ogg" noloop
    pause .8
    play sound3 "audio/crt/static2.ogg" noloop
    show start_flicker
    hide crt1
    hide crt2
    hide crt3
    hide crt4
    hide crt5
    hide crt6
    pause 1
    play sound "audio/crt/text1.ogg"
    show crt7 at crt(x=0.6, y=0.5, step=0.012), crtf with wipef
    play sound "audio/crt/text1.ogg"
    show crt8 at crt(x=0.6, y=0.5, step=0.012), crtf with wipef
    play sound "audio/crt/text1.ogg"
    show crt9 at crt(x=0.6, y=0.5, step=0.012), crtf with wipef
    play sound "audio/crt/text1.ogg"
    show crt10 at crt(x=0.6, y=0.5, step=0.012), crtf with wipef
    pause .5
    play sound "audio/crt/text1.ogg"
    show crt11 at crt(x=0.6, y=0.5, step=0.012), crtf with wipef
    window auto
    "{i}USB device...?{/i}"
    "I check under the desk, where the main unit sits entangled by plugs, rust and softly whining electronics."
    "Sure enough, there's a USB drive plugged in, smaller than a matchbox. I'd never noticed it before. It certainly hadn't been there when I helped [mc] build the thing."
    "He's locked out all other functions...? This is {i}weird{/i}. All the computer does now is preserve whatever's on that drive."
    m "What the hell are you hiding, [mc]?"
    window hide
    play sound "audio/crt/typing.ogg"
    show o
    pause 0.06
    show p
    pause 0.11
    show e
    pause 0.11
    show n
    pause 0.41
    show u
    pause 0.16
    show s
    pause 0.09
    show b
    pause 1
    play sound2 "audio/crt/glitch3.ogg" noloop
    pause 1
    hide crt7
    hide crt8
    hide crt9
    hide crt10
    hide crt11
    hide o
    hide p
    hide e
    hide n
    hide u
    hide s
    hide b
    play sound3 "audio/crt/static2.ogg" noloop
    show start_flicker
    pause .5
    play sound "audio/crt/text1.ogg"
    show crt12 at crt(x=0.6, y=0.5, step=0.012), crtf with wipef
    play sound "audio/crt/text1.ogg"
    show crt13 at crt(x=0.6, y=0.5, step=0.012), crtf with wipef
    pause .5
    play sound "audio/crt/text1.ogg"
    show crt14 at crt(x=0.6, y=0.5, step=0.012), crtf with wipef
    pause 1
    window auto
    "Ugh. Knowing [mc], I could spend a thousand years here and never crack this. It'll be some random selection of letters and numbers. He knows how to dupe me."
    "Ah well. Guess I'm doing this the hard way - by hand. I'll break into this thing one way or another."
    window hide
    hide crt_noise onlayer front
    scene bgbam1
    with dis_m
    stop background fadeout 2
    window auto
    "I kneel down, dip my head under the desk and reach for the data drive."
    "My fingers have barely touched the device before suddenly, violently-"
    play sound "audio/byte_shock.ogg"
    play sound2 "audio/byte_shockbg.ogg"
    pause 0.4
    hide bgblack
    show elec_1 at shock_fade
    show shockm at crt(x=0.6, y=0.5, step=0.012), crtf, shock_fade2
    show big_shock
    camera at weak_pant_idle(bob=9, pant=2.5, base_zoom=1.07)
    m "{size=60}{b}Argh!{/b}{/size}" with hpunch
    hide shockm with dis5
    "I've been electrocuted before, but never like {i}that{/i}. It was like getting decked in the face by an avalanche."
    "Below, I hear Ed shouting my name, scrambling up the stairs towards me."
    e "{b}Mylo?! {size=40}{i}Mylo?!{/i}{/size}{/b}" with hpunch
    m "{bt=3}Ngh... I'm fine...{/bt}"
    stop sound2 fadeout 6
    hide elec_1 with dis5
    "My fur still feels like it's buzzing. My head is reeling. Fuck me, that hurt... way more than it should have."
    "When the shock hit me, my fingers had sealed around the USB drive and wrenched it clean from the socket."
    "Still reeling, I pinch the thing between my fingertips and turn it over."
    play sound2 "audio/mv_start.ogg" noloop
    pause .6
    stop background2
    play background "audio/mylo_vision.ogg"
    show mylovision_f
    camera at mylo_vision
    show bgbam1:
        matrixcolor SaturationMatrix(0)
    show crt_noise
    show mylovision at spin(30):
        subpixel True
        xalign 0.5
        yalign 0.5
        xanchor 0.5
        yanchor 0.5
    "{i}Definitely salvaged. Wear and tear puts it at a hundred years old.{/i}"
    "{i}Cleaned. Dirt in recesses looks older. The screws were replaced – none of them match. It's been opened up and tinkered with.{/i}"
    "{i}Logo is faint, but large – ExoTech. Covers the whole thing. An employee's drive: not for personal use. There's a-{/i}"
    play sound "audio/mv_end.ogg"
    pause .1
    play background "audio/outdoor_atmos3.ogg"
    show mylovision_f
    show bgbam1:
        matrixcolor SaturationMatrix(1)
    hide crt_noise
    hide mylovision
    camera
    "I freeze. Carved carefully into the plastic coat with a small knife are tiny glyphs."
    play sound4 "audio/heartbeat_fast.ogg" fadein 2
    "He put a {b}ward{/b} on this...? {w}Wh... why? {w}Why would he...?"
    stop sound4 fadeout 4
    play sound "audio/door_crash.ogg"
    "The door flies open with a loud crash. Ed storms into the room." with hpunch
    show ed shock at centere2 with dis
    e "Mate, what happened?!"
    m "Got zapped."
    show ed wat at jolt
    e "Zapped?"
    m "Electrocution. It's, uhh... it's when the power cables try to fuck you."
    "Ed pulls me to my feet while he looks fearfully at the computer I'm glaring at, perplexed."
    show ed wat at jolt
    e "What is that thing?"
    m "[mc] used it for-... something. I tried to look."
    show ed shock with dis
    e "And it... {i}zapped{/i} you?!"
    "I limp back over to the monitor. The machine has completely shut down. I jab the power button, but nothing happens."
    show ed n with dis
    m "Great. It's dead."
    "I check the main unit. Everything is still plugged in as it should be, but the whole thing has been completely fried. A faint trail of smoke is rising from within."
    show ed wat with dis
    e "Gods, that smells bad."
    "I stand up, staring at the small USB drive in my hand."
    show ed nm with dis
    e "What's that?"
    show ed n with dis
    m "It was plugged into the computer. The Zephyr used to store digital information on these."
    show ed nm with dis
    e "Like a book?"
    show ed n with dis
    m "In a way, yeah. [mc] never mentioned it before..."
    show ed wat with dis
    e "Could you still read it?"
    m "Doubt it... whatever was on here is probably gone now."
    m "Do I-... look okay?"
    show ed nm with dis
    e "A little fizzy, but yeah. Why?"
    show ed n with dis
    m "[mc]-... ugh, he put a ward on the drive. He didn't want anyone reading this. Even me."
    hide ed with dis
    "As I'm turning the drive over in my hand, Loken arrives at the door."
    show ed wat at lefte1
    show loken nm at rightl1
    with dis
    l "Mylo, you are injured?"
    show loken wat with dis
    "I hold the drive up to Loken. He tilts his head."
    m "Do you know anything about this?"
    show loken wat at jolt
    l "I do not."
    m "{size=18}Secrets within secrets. Always the same song and dance with him...{/size}"
    show loken nm with dis
    l "You are believing this drive may tell us where [mc] has travelled?"
    show loken n with dis
    m "I thought so. Thing's fried now. Maybe I could fix it, but-... eh. He still password protected it."
    "Still feeling the sting of static in my fingertips, I pocket the USB drive."
    show loken scowlm with dis
    l "Mylo, I have searched downstairs thoroughly. There is nothing that will tell us where [mc] has gone."
    show loken scowl
    show ed sad
    with dis
    e "Yeah, chap. Same here. Unless you found something else, I think this place was a bust. We got nothing."
    show loken wat
    show ed wat
    with dis
    "My eyes flick up to the pair of them. I grin."
    show ed scowl at jolt
    e "Ugh, he's doing the smile..."
    show loken wat at jolt
    l "The smile?"
    show ed scowl at jolt
    e "His stupid smug {i}'I know something you don't'{/i} face."
    m "Have faith, my little velvet fuck socks. I brought you here for a reason."
    show ed roll with dis
    e "Go on then, asshole. Tell us."
    show ed n with dis
    m "[mc] and I were working on something big. Something {b}real{/b} big. Something {b}so{/b} big that if the wrong people learned about it, we'd be in deep shit."
    "Shooting Ed a satisfied wink, I head for the door-"
    play sound "audio/byte_shock_smol.ogg"
    show elec_1 at shock_fade
    show smol_shock
    camera at weak_pant_idle(bob=9, pant=2.5, base_zoom=1.07)
    "-but a sharp, sudden pain like a lightning bolt grips me. Like ice shattering in my bones. It passes in a heartbeat but leaves me clutching my head in anguish." with hpunch
    show loken shock at jolt
    show ed shock at jolt
    hide elec_1 with dis3
    e "Whoa! You okay?"
    "Ed puts his hand on my shoulder. I peel it off, nodding."
    m "Ugh... fine. Think I'm still-... a little woozy."
    show loken scowlm
    show ed wat
    with dis
    l "You may be injured. Move with patience."
    show loken scowl with dis
    "I turn away and lead them out of the room, but I can't ignore an odd, unsettling feeling that's fermenting deep in my gut."
    scene bgbam2
    camera
    with swipe
    show ed n at lefte1
    show loken n at rightl1
    with dis
    m "[mc] wasn't being sentimental when he chose this place. There was another reason."
    show ed nm with dis
    e "Working power?"
    show ed n with dis
    m "...There were {i}two{/i} reasons."
    show loken wat at jolt
    show ed wat at jolt
    "I drop down to one knee, running my hand over the rug that's been thrown over the floor."
    m "Don't tell anyone what you're about to see, okay? If the Automonks find out, they'll start a war over it."
    show loken scowlm with dis
    l "Mylo... what have you {i}done?{/i}"
    show loken scowl with dis
    m "Before the Cascade started, there was a lot of construction being planned in this village. The Zephyr had their own ways of getting around. Cars. Bikes. Planes. Boats. All sorts."
    m "But the folks here at Maplestead had no easy way of getting to New Cypress."
    show ed wat at jolt
    e "New Cypress?"
    m "Better known today as Devil's Crag."
    hide loken
    hide ed
    with dis
    "I grab the corner of the rug and whip it away, revealing the aging floorboards beneath. Loken and Ed exchange a baffled glance."
    play sound "audio/floorboards.ogg"
    "With a heave, I start peeling the floorboards, one by one, out of place and stacking them to the side."
    "Their expressions turn from confusion to bewilderment as, piece by piece, I reveal the circular hole concealed beneath."
    "The hole is barely a metre and a half wide. Light reaches down an arm's length, revealing an illuminated tunnel below. A rope ladder sits at one side, pinned haphazardly to the stone walls."
    show ed wat at lefte1
    show loken wat at rightl1
    with dis
    e "You dug a hole?"
    m "I call it the Devil's Asshole."
    show ed roll at jolt
    e "Of course you do."
    show loken nm
    show ed angry
    with dis
    l "There is treasure within the Devil's Asshole?"
    show loken wat with dis
    m "{size=20}{bt=3}Pfffheheh...{/bt}{/size}"
    show ed shout at jolt
    e "{b}Mylo!{/b}" with hpunch
    show ed scowl with dis
    m "Sorry. Yeah, definitely treasure. Of a sort."
    show loken scowlm with dis
    l "Explain."
    show ed wat
    show loken scowl
    with dis
    m "Better if I show you. Follow me."
    show ed shock at jolt
    e "Whoa, whoa! I am {b}not{/b} going down that bloody hole, mate! I won't even fit! It's tiny!"
    show ed blush with dis
    m "Just suck your gut in and you'll be fine."
    show loken nm
    show ed blush2
    with dis
    l "Hm. It is safe to enter the Devil's Asshole?"
    show loken wat with dis
    m "{size=20}{bt=3}Heheh...{/bt}{/size}"
    show ed shout at jolt
    e "{b}{size=45}Mylo!{/size}{/b}" with hpunch
    show ed scowl with dis
    m "Sorry. Yeah, it's safe. It hasn't collapsed in ten years of working down there."
    show loken scowlm with dis
    l "I am unconvinced."
    show loken scowl with dis
    m "What if I told you [mc] went down here before he vanished?"
    show loken wat
    show ed wat
    with dis
    l "You are certain?"
    m "It's the {b}only{/b} possibility."
    "I shuffle closer and prepare to lower myself down-"
    play sound "audio/byte_shock_smol.ogg"
    play sound2 "audio/byte_shockbg.ogg"
    show elec_1 at shock_fade
    show smol_shock
    m "Ngh..." with hpunch
    "Another flash of pain – a jolt of some unnatural voltage, like a needle to the brain."
    show ed shock at jolt
    show loken shock at jolt
    e "Mate? You okay?"
    m "{i}Fine.{/i} Just-... getting these weird-... zaps."
    show loken scowlm with dis
    l "Zaps?"
    show loken scowl
    show ed wat
    with dis
    stop sound2 fadeout 3
    m "Yeah, just-... woozy. From the shock."
    show loken nm with dis
    l "Hmm. We should delay this task until we are certain-"
    show loken wat at jolt
    m "We're not waiting."
    show loken scowlm with dis
    l "Mylo-"
    show loken scowl with dis
    m "No more delays. We're going."
    hide loken
    hide ed
    with dis
    "Trying desperately to hide the pain, I start shimmying down to the rope ladder."
    show ed blush2 at centere2 with dis
    e "Uhh, mate? There's no way that ladder's gonna' hold my weight."
    show ed wat with dis
    m "If it snaps, it's not that far down. Just be sure to land directly on my face with your mighty mustelid buttocks."
    show ed angry with dis
    e "That would definitely kill you."
    m "I'd die happy."
    hide ed with dis
    "Ignoring the dubious stares from Ed and Loken, I start climbing down. My tail drags against the walls of the hole."
    play background2 "audio/underground_atmos.ogg" fadein 2
    stop background fadeout 2
    scene bgbam7
    show elec_1 at shock_fade
    with swipe
    play sound2 "audio/byte_shockbg.ogg" fadein 4
    "All the while, electricity creeps painfully through my eyes."
    show shockm at crt(x=0.6, y=0.5, step=0.012), crtf, shock_fade2 with dis3
    "My feet hit the ground, but the attack isn't getting any better. I clutch my head, desperately willing the pain away. Gods, it's hard to even stand up straight."
    e "Mylo?"
    m "Ngh-... y- yeah! Yeah, come on down!"
    stop sound2 fadeout 4
    hide shockm
    hide elec_1
    with dis3
    "The rope ladder creaks as Ed descends. I step aside, clenching my jaw to focus."
    show ed shock at centere2 with dis
    e "Are you alright? You look like shit."
    "I lower my voice, checking Loken isn't in earshot yet."
    show ed n with dis
    m "Keep having these-... flashes."
    show ed wat with dis
    e "Still? We gotta' take a break! That shock could've messed you up, chap!"
    m "I'm fine. Don't tell the dog. He'll overreact."
    show ed shout at jolt
    e "Good! You might be really hurt!"
    show ed scowl with dis
    m "Shh! Just-... watch my back, okay? If I look rough, just keep me-"
    "I cut myself off quickly as Loken joins us. We have to step aside to give him room."
    show ed roll at lefte1
    show loken nm at rightl1
    with dis
    l "Mylo. Tell us the purpose of this place."
    show ed n
    show loken n
    with dis
    m "The Zephyr made these tunnels before the Cascade. We just had to dig into them. [mc] already knew about them. They were directly below his house."
    show ed nm with dis
    e "What was it, an escape tunnel or something?"
    show ed n with dis
    m "C'mon. I'll show you."
    scene bgbam10 with swipe
    l "I have never seen caves like this."
    m "The Zephyr builders were trying to extend the rail even further, but it was understandably put on hold once Soulcreek fucked everything sideways."
    m "At first, [mc] and I just wanted to tap the power cables that run through here. Then I got a different idea."
    "I duck down through a narrow opening into a larger, darker open space."
    scene bgbam8 with swipe
    m "Tadaa."
    "..."
    e "Uhh? Another tunnel?"
    m "It's an old Zephyr rail track."
    e "A {i}what?{/i}"
    m "For trains! Powered cars that run the track at crazy speeds!"
    l "These tunnels are no longer functional."
    m "When they were, you could get to Devil's Crag and back in about five minutes."
    e "We're going to Devil's Crag? This is why I hate your surprises."
    l "Mylo, to operate these rails requires the correct carriages. We do not have these."
    m "I'm glad you brought that up."
    scene bgbam9 with swipe
    m "Here it is. My finest work yet."
    show ed wat at lefte1
    show loken wat at rightl1
    with dis
    "I step in front of Ed and Loken with my arms spread proudly like a showman magician."
    "The salvaged train consists of two carriages, parked alone in a maze of tracks that intersect and twist about one another."
    show ed wat at jolt
    e "You {i}built{/i} this hunk of crap?"
    m "Don't talk about the Penetrator like that!"
    show ed angry at jolt
    e "You called it the {i}Penetrator...?{/i}"
    m "Blood, rust, and blasphemy. That's what went into this."
    show ed roll at jolt
    e "{size=18}Of course you fucking did.{/size}"
    show ed wat with dis
    m "Ten years of crawling through collapsed tunnels, prying open doors welded shut since before any of us were born."
    show ed shock at jolt
    e "Ten years? On {i}this?{/i}"
    m "On and off. Mostly off. Sometimes unconscious. Usually drunk. Took me a couple of years to find carriages that weren't rust and bolts."
    show ed wat with dis
    "I tap the side of the cart."
    m "Then came the power problem. The original generators were dust, so I tore apart half a dozen old caravans for wiring and built my own from dead turbines."
    m "Ran copper all the way down here by hand. Burned my fingerpads off twice."
    show loken wat at jolt
    l "[mc] was also involved in this project?"
    m "He did a lot of the heavy lifting. Literally. Moved the cart here using magic. I wasn't pushing the thing myself, and the rats refused to help."
    m "The carriages were wrecks when I found them. Scavenged steel plates from the surface, reforged half the frame, rewired the guidance magnets and built a starter from an old mining rig."
    m "Even patched up the air filters so we don't choke to death on our own farts. You're welcome."
    show loken scowl
    show ed shock
    with dis
    e "Whoa, whoa, whoa. You're saying the Pene-... this {i}thing{/i} actually {i}works?{/i}"
    show ed blush with dis
    m "After I jury-rigged the coupling to keep it on the track's guidance system, she works! We've got transport! Real transport! Fast, quiet, reliable!"
    show loken scowl at jolt
    show ed angry at jolt
    "..."
    m "Okay, maybe not quiet. Or fast. Or reliable. Still, she's beautiful, isn't she? Feel free to drop down and suck my cock in amazement."
    show ed n
    show loken n
    with dis
    "I lean against the carriage wearing my most self-satisfied grin, basking in my genius. I can't help it. I'm proud of this thing."
    show loken nm with dis
    l "Hm. What you and [mc] have achieved is impressive. Travelling to Devil's Crag would be faster and safer."
    show loken scowl at jolt
    l "But I have concerns. The tunnels that carry these rails pass beneath the Blackzones. There may be Demons or Informed within them."
    m "Nope, we're clear. [mc] and I did a run up the rails and sealed shut any openings. Almost welded my hole shut, but the line's clear."
    show loken wat with dis
    m "Even if it's not, any Informed that wanders onto the tracks will be smeared into paste when the Penetrator hits them."
    show ed scowl at jolt
    e "Stop calling it that!"
    m "It's her name!"
    show ed roll at jolt
    show loken scowlm with dis
    l "I am still unsure if using the Old Knowledge in this way is safe. If the Automonks discover-"
    show loken scowl
    show ed wat
    with dis
    m "Yeah, I know. They'd be all over it. That's why we kept it secret, even from you guys. Dangerous tech."
    show ed wat with dis
    e "It's, uhh... it's real nice, chap. Doesn't help us find [mc] though. I mean, if you're saying he went to Devil's Crag we could've just walked there from Illayla."
    m "We're not going to Devil's Crag."
    show loken wat at jolt
    "I wince, glancing at Loken."
    m "The rails go further than that."
    m "A lot further..."
    show loken scowlm at jolt
    l "Mylo...?"
    m "Nihilis is real, Loken."
    show loken blush at jolt
    "It's the first time in a good decade that I've seen him rendered speechless in shock."
    l "You are-... this train goes-... {i}beyond{/i}...?"
    show ed wat at jolt
    e "You've lost me. What's Nihilis?"
    show loken blush at jolt
    l "{size=18}It cannot be real...{/size}"
    m "Nihilis is a Blackrunner myth. At least, it {i}was{/i}."
    m "What happens if you travel outside the Hushed Lands?"
    show ed nm with dis
    e "Nothing. It's just endless Blackzones. Everyone knows that."
    show ed n with dis
    m "Nihilis assumes those endless Blackzones aren't endless at all. It's the theoretical world outside these mountains."
    show loken blush at jolt
    l "{size=18}It does not exist...{/size}"
    m "Well, the Blackzones aren't endless. They're not even that big."
    show ed blush with dis
    m "This train can take us to Nihilis. [mc] and I found it. It's real."
    show ed shock with dis
    e "Mate, you-... you can't be serious!"
    m "Deadly serious. With the Penetrator, we can get in and out of the Hushed Lands in less than an hour."
    show ed shock at jolt
    e "So you-... you've seen Nihilis?! You've seen what's out there?!"
    show ed wat with dis
    m "Kind of. We pushed the train as far as it would go, just to see how far the tracks went. We were still moving after an hour with no end in sight, so we turned back. Never stepped off the train."
    m "But we know it's there. There's a world outside of the Hushed Lands, guys. Blackzone free."
    show loken blush at centerl2
    hide ed
    with dis
    "Loken is still staring at the carriage, speechless. He looks {i}scared{/i}."
    m "Uhh, hey, before you get mad-"
    show loken snarl at jolt
    l "{i}Mylo{/i}..."
    m "Okay, see, this is why I didn't tell you-"
    show loken scowlm with dis
    l "This is-... you should {b}not{/b} have done this..."
    m "Loken, just-"
    play sound "audio/loken_growl2.ogg"
    show loken shout at jolt
    l "{b}No!{/b} This technology is irresponsible! Dangerous!" with hpunch
    show loken snarl at jolt
    l "The Automonks would create a war to take control of this!"
    show loken scowl with dis
    m "Yes, I fucking know, okay?! We-"
    show loken shout at jolt
    l "We do not know what is out there! You may have also opened the way for others to come {b}in!{/b}"
    show loken scowl with dis
    m ".{w=.2}.{w=.2}.{w=1}It was mostly [mc]'s idea."
    play sound "audio/loken_growl6.ogg"
    show loken snarl at jolt
    l "Rrr!" with hpunch
    hide loken with moveoutright
    "Loken turns his back to us, storming off to inspect the rest of the carriage. I wince."
    show ed blush2 at centere2 with moveinleft
    e "Damn. He's pretty mad."
    m "Ugh... yeah. He hasn't growled like that in a long time."
    show ed nm with dis
    e "What's his beef?"
    show ed n with dis
    m "Nudging the status quo tends to piss the Blackzones off. [mc] and I have drawn Demons to us a few times tapping into old Zephyr tech."
    show ed nm with dis
    e "I'm guessing this goes against the Path?"
    show ed n with dis
    m "Most of us ignore the Path, to be honest. Nihilis isn't a solution to the Blackzones. It just proves there's more out there."
    m "The very {b}idea{/b} is terrifying to most people."
    show ed wat with dis
    "Ed drifts over to my side, running a hand over the carriage. His brow dips thoughtfully."
    show ed nm with dis
    e "I get it, chap. You're thinking [mc] went into Nihilis."
    show ed n with dis
    m "Had a strong feeling. Now I've come down here, I know for sure."
    show ed nm with dis
    e "How's that, then?"
    show ed n with dis
    m "When I built the Penetrator, I built three carriages. One for me, one for [mc], and one for the generator to run them."
    show ed wat with dis
    e "And there's only {b}two{/b}..."
    m "Exactly. What happened to the third? Did he {i}eat{/i} it? Nah, [mc] has taken it. Maybe if we follow the tracks we could find where he parked."
    show ed wat at jolt
    e "But you said you need the generator to-"
    m "Magic, dipshit. He doesn't need a generator."
    show ed sad with dis
    e "Ehh. Mylo, it's been {i}five years{/i}. Even if we followed the track to his carriage, why would he just hang around it for all this time?"
    show ed nm with dis
    e "You're talking about finding someone in a place we've never been. We don't know what's out there and we don't know how big it is."
    show ed n with dis
    m "But that's the point! What if the Affliction can't be cured in the Hushed Lands?"
    show ed wat with dis
    m "Look, I said I'd find his trail. I found it, so let's follow it. We find the missing carriage, and maybe the trail continues there."
    show ed wat at jolt
    e "And if it doesn't?"
    m "We'll jerk off or something. I dunno'."
    show ed angry with dis
    e "You want us to follow you to the {i}literal{/i} edge of the world?! No one has {b}ever{/b} gone to Nihilis."
    m "You didn't even know what Nihilis {i}was{/i} just now!"
    show ed scowl at jolt
    e "So?! Maybe [mc] did go out there, but-... mate, what if there's more Demons? They could be even worse than the ones we have here!"
    show ed blush with dis
    m "Ed, drop the act. You're in."
    show ed scowl at jolt
    e "How the hell do you know?!"
    show ed blush with dis
    m "Cos you're {i}Ed{/i}. The otter who hates being nothing. You've got the same dysfunction [mc] and I have. You're {i}dying{/i} to see what Nihilis is made of."
    show ed blush2 with dis
    m "And we'll be the first to explore it."
    show ed blush2 at jolt
    e "Ehhh... could be dangerous..."
    m "And that's exactly why you've already decided."
    show ed roll at jolt
    e "...Ugh."
    show ed angry with dis
    e "You know me too well."
    show ed n with dis
    "Ed sighs, giving the carriage a final rap with his knuckles."
    show ed nm with dis
    e "Alright. I'm in. You already had me at 'rescue a witch'. Add 'discover new lands' on top? Fuck, you {i}really{/i} should've led with that when you first showed up."
    show ed n with dis
    m "I wanted to. Couldn't risk you accidentally spilling it to Loken."
    show ed scowl at jolt
    e "What's that supposed to mean?"
    m "You're a bit of a blabber."
    show ed scowl at jolt
    e "Jerk."
    show ed blush2 with dis
    e "Uhm, speaking of which..."
    "He nods his head past my shoulder."
    show ed blush2 at jolt
    e "I think he's still pissed at you."
    "I turn around to see Loken examining the carriage as though it were a bomb primed to explode."
    m "You get why I didn't say anything now?"
    show ed angry with dis
    e "You built a literal backdoor into oblivion. Of course it's messing him up."
    show ed blush2 with dis
    e "Looks like we might be hunting [mc] on our own."
    m "Pfft. If I could weaponise the stick up his ass [mc] wouldn't stand a chance."
    show ed n with dis
    m "Leave it with me. I'll talk to him."
    show ed nm with dis
    e "Alright. All you, then."
    hide ed with dis
    "I nod, giving Ed a thankful pat to the shoulder before marching back over to Loken."
    show loken scowl at centerl2 with dis
    m "Hey. Big dog."
    show loken scowl at jolt
    l "Mm. Small cat."
    m "You still pissed?"
    show loken scowlm with dis
    l "Yes."
    show loken scowl with dis
    m "Did you really expect anything less from [mc]?"
    show loken scowl at jolt
    l "No, but it does not change my opinion. You have created a door to an unknown. You have taken great risk in opening these lands to Nihilis."
    show loken scowlm with dis
    l "Now, attempt your manipulation."
    show loken scowl with dis
    m "Eh?"
    show loken scowl at jolt
    l "You are here to manipulate me into travelling to Nihilis."
    show loken wat with dis
    m "Ah, c'mon! I was-... I wasn't gonna'-..."
    show loken nm with dis
    l "Begin. I will listen."
    show loken n with dis
    m "Tch. Sounds like you've already made up your mind."
    show loken roll with dis
    l "Then if you wish to change it, do so. Without lies."
    show loken scowl with dis
    m "Ugh. I'm not good at the whole 'honesty' thing."
    show loken roll at jolt
    l "Begin."
    show loken scowl with dis
    m "Fuck... okay, fine. But we never talk about it again."
    show loken nm with dis
    l "Agreed."
    show loken n with dis
    m "Alright. Honesty. I can do that..."
    m "Here goes."
    m "You're a tedious, obstinate, stuck-up old bint."
    show loken wat at jolt
    "..."
    show loken roll at jolt
    l "Perhaps you should stick to lying."
    show loken scowl with dis
    m "Wait, wait, let me finish!"
    m "You're a tedious, obstinate, stuck-up old bint {w}without [mc]."
    show loken wat at jolt
    m "Loken, c'mon – you bust your nut protecting Illayla, but these people aren't going to change."
    m "You're the {b}greatest{/b} Blackrunner there's ever been, and the only times you ever do anything that's worth a damn are when [mc] ropes you into it."
    show loken scowlm with dis
    l "..."
    m "You proved Demons can leave the Blackzones, discovered [mc]'s algorithm, learned about Ascendancy and helped save Illayla from Glitch – all within a couple of weeks of meeting him."
    m "Hell, if it wasn't for [mc], you'd still be Drevonia's lapdog."
    show loken wat with dis
    m "You wanna' follow the Path? Like Nitro?"
    "I gesture at the train carriages."
    m "There it is. That's the next step. Hell, we haven't even {b}left{/b} yet and there's a cure for the Affliction on the line."
    show loken scowl with dis
    m "You want honesty? Fine. I needed you here to help manipulate [mc]. But going to Nihilis for the first time? Nobody, I mean {b}nobody{/b}, is more qualified to do that than you."
    m "Because, let's be honest, Ed and I are gonna' fuck it up."
    m "You don't need [mc] here to tell you that I'm right."
    m "And you know that Aeyon would say the same thing."
    show loken blush with dis
    "..."
    show loken sad at jolt
    l "Hm."
    show loken scowl at jolt
    l "You will heed my counsel."
    m "We will heed your counsel."
    show loken scowl at jolt
    l "You will not place Illayla at risk."
    m "We will not place Illayla at risk."
    show loken scowl at jolt
    l "You will make obtaining a cure for the Affliction a priority."
    m "..."
    show loken snarl at jolt
    l "{b}Mylo!{/b}" with hpunch
    show loken scowl with dis
    m "{b}Fine!{/b} We'll make sure we get the fucking cure! {size=18}Gods...{/size}"
    show loken nm with dis
    l "Then inform Ed to prepare himself. We may encounter Demons far more powerful than those here."
    show loken n with dis
    m "[mc] and I never sensed anything out there when we-"
    show loken wat with dis
    l "[mc] did not inform you of Gaia?"
    m "What the fuck is Gaia?"
    show loken blush2 with dis
    l "Hm. When we find him, you will ask him that question yourself."
    show loken nm with dis
    l "You have not explored Nihilis before today?"
    show loken n with dis
    m "Like I said, we rode the train for an hour once to see how long the tracks went. They never ended, so we turned back. That's all. We saw enough to know there's a world out there."
    show loken nm with dis
    l "Tell me how you will locate [mc]."
    show loken n with dis
    m "He took one of the train carriages. If we follow the track, we'll find it. We might not find {i}him{/i} there, but it'll get us close."
    show loken scowlm with dis
    l "Okay. Now you must make me a promise."
    m "Uh oh."
    show loken nm with dis
    l "We do not know why [mc] has not yet returned. He may still be attempting to locate this cure. He may be attempting something else."
    show loken scowlm with dis
    l "When we find him, we present ourselves to him as assistance. We will help him obtain his goals. We will do this {b}before{/b} attempting to bring him home."
    show loken scowl at jolt
    l "Promise me this."
    m "Loken, what if he's up to something-"
    show loken roll at jolt
    l "-if he is compromised, I will handle it. You will {b}not{/b}."
    show loken scowlm with dis
    l "Tell me if you understand."
    show loken scowl with dis
    m "Understood."
    show loken nm with dis
    l "Good. Then prepare this train for the journey. We are leaving."
    show loken n with dis
    m "Fuck yeah."
    "..."
    show loken wat with dis
    m "Y'know, I-... I don't {i}hate{/i} you. Not like [mc]. I just-... think you should be doing more."
    show loken scowl with dis
    l "Mhm."
    show loken scowlm with dis
    l "I am here now, with you. I am doing more."
    show loken scowl at jolt
    l "You are satisfied with this?"
    m "I mean, a real sloppy gobjob would-"
    play sound "audio/byte_shock_smol.ogg"
    play sound2 "audio/byte_shockbg.ogg" fadein 4
    show elec_1 at shock_fade
    show big_shock
    camera at weak_pant_idle(bob=9, pant=2.5, base_zoom=1.07)
    m "Ngh..." with hpunch
    show loken shock at jolt
    l "Mylo?"
    play sound3 "audio/heartbeat_fast.ogg" fadein 2
    m "Just-... give me a second."
    "Shit, it's back. That {i}pain{/i}."
    play sound4 "audio/drone1.ogg" fadein 4
    stop background2 fadeout 4
    "But this time it's worse. It doesn't pass in a heartbeat – it lingers, clawing into my brain and scratching behind my eyes. I try to ignore it, but it grows too severe."
    m "Loken, I-... I think..."
    play sound "audio/byte_shock.ogg"
    pause 0.4
    show shockm at crt(x=0.6, y=0.5, step=0.012), crtf, shock_fade2
    show big_shock
    camera at weak_pant_idle(bob=9, pant=2.5, base_zoom=1.07)
    m "{b}Argh!{/b}" with hpunch
    show loken snarl at jolt
    show shockbg at crt(x=0.6, y=0.5, step=0.012), crtf, shock_fade2 with dis2
    l "{b}Mylo!{/b}" with hpunch
    "I can't hide it this time. I clutch both hands over my head, crushing my eyes shut and gritting my teeth in agony."
    hide loken with dis
    "Something is-... slithering in my soul..."
    e "{b}Mylo, look at me! Snap out of it!{/b} Loken, what's happening to him?!" with hpunch
    l "I do not know. Hold him."
    "I feel my muscles spasm. My eyes glaze over."
    "I collapse. Ed falls beside me, trying to hold me still."
    "Loken fumbles with my neck, checking my throat for obstructions."
    "And I just writhe. Snarling, flailing, suffering."
    "And then-"
    window hide
    play sound "audio/chapter_boom.ogg"
    scene bgblack
    camera
    stop sound2 fadeout 4
    stop sound3
    stop sound4
    show shockm at crt(x=0.6, y=0.5, step=0.012), crtf, shock_fade2
    show big_shock
    show elec_1 at shock_fade
    pause 0.1
    hide elec_1
    hide shockm
    hide big_shock
    with dis3
    pause 6
    play sound "audio/byte_shock_smol.ogg"
    stop sound2
    scene bytebg
    show shockm at crt(x=0.6, y=0.5, step=0.012), crtf, shock_fade2
    show big_shock
    show elec_1 at shock_fade
    pause 0.1
    hide elec_1
    hide shockm
    hide big_shock
    with dis3
    pause 6
    window auto
    ".{w=.2}.{w=.2}.{w=1}{i}Huh?!{/i}"
    "Electric shock my ass. I knew it. I {i}fucking{/i} knew it. That USB drive wasn't warded. It was a {i}cursed.{/i}"
    "Okay, okay... don't panic. {b}Don't fucking panic, you stupid fuck!{/b} You can handle this... it's just magic."
    play sound3 "audio/heartbeat_fast.ogg" fadein 4
    "{i}{size=18}Evil, corrosive, corrupt magic...{/size}{/i}"
    "It's like a nightmare. Knowing his power is {i}inside{/i} me. Powerless to stop it, completely in the dark."
    "Unless..."
    stop sound3 fadeout 3
    m "[mc]?"
    "..."
    m "I know this is you! Cut this shit out!"
    "..."
    m "{b}Hey! Fuckface!{/b}" with hpunch
    play sound "audio/ed_punch_ch1.ogg"
    show byte scared at byte_1(rise_time=0.32)
    b "{b}{size=40}Argh!{/size}{/b}" with hpunch
    m "{b}{size=40}Argh?!{/size}{/b}" with hpunch
    show byte angrycross at byte_2(zoom_time=0.25, close_zoom=2.5), shake
    pause 0.25
    b "{b}{size=50}ARGGHH?!{/size}{/b}" with hpunch
    m "{b}{size=50}ARRGHH!{/size}{/b}" with hpunch
    show byte angrycross at byte_3(close_zoom=2.5, spin_time=0.25, drop_time=0.16)
    pause .2
    play sound "audio/ed_hug.ogg"
    b "{b}{size=50}WHAAAHH?!{/size}{/b}" with hpunch
    hide byte
    show byte sad at truecenter with digiwipef
    play background "audio/byte_music.ogg" fadein 6
    m "Get away from me, button of death!" with hpunch
    show byte scared at jolt
    b "Who are you?! What's going on?!"
    show byte sad with dis
    m "Ed?! Loken?! Help! I'm being held hostage by a kidney stone!"
    show byte angrycross at jolt
    b "I'm an AI, jerk!"
    show byte sad with dis
    b "I-... I think I am, anyway?"
    m "...Okay, I'm tripping off my ass."
    show byte thinking with dis
    b "Yeah, no. This is real."
    show byte scared with dis
    b "I've been installed on your subconscious memory drive. My purpose is to-... {w}I don't even know! Why am I even here?!"
    show byte wat with dis
    m "...Talk. Now."
    show byte talkl with dis
    b "My name's Byte. I'm a-"
    show byte wat2 at jolt
    m "-sentient haemorrhoid. Here to judge me for my sins. I knew it. I've had this nightmare before."
    show byte angrymouth at jolt
    b "What?! No! I'm an artificial intelligence!"
    show byte thinking with dis
    b "Wait, no. That's not right. I'm-... something else. I just can't remember."
    show byte wat with dis
    m "I'm definitely tripping off my ass."
    show byte scared at jolt
    b "I swear, [mc], I have no idea how I-"
    show byte wat2 with dis
    m "Whoa, whoa! You know [mc]?"
    show byte annoyed with dis
    b "Uhm. Yes? Isn't that you?"
    m "I'm {i}Mylo!{/i}"
    show byte thinking with dis
    b "That-... no. That can't be right. Are you sure?"
    m "Do I look like a human to you?!"
    show byte scared with dis
    b "But-... but how's that possible?"
    show byte thinking at jolt
    b "Wait, you're not [mc]. Who are you?"
    show byte wat2 with dis
    m "Mylo! Not [mc] – {b}Mylo!{/b}"
    show byte thinking with dis
    b "Uh, right. Sorry."
    "..."
    show byte annoyed with dis
    b "Uhm, hello?"
    show byte wat at jolt
    m "Shut up. I'm trying to figure this out."
    "..."
    show byte scared at jolt
    m "Stop it."
    show byte annoyed at jolt
    b "I didn't say anything."
    m "You're {i}thinking{/i}. It's annoying."
    show byte annoyed2 with dis
    "..."
    show byte wat with dis
    m "No... no way, that can't be-... you can't be..."
    show byte thinking with dis
    b "What? What is it?"
    m "Ascended Demon..."
    show byte scared at jolt
    b "{b}Excuse me?!{/b} No, I'm-... {i}Ascended...?{/i} {b}Huh?!{/b}"
    m "No... no, it makes sense. Fuck me, it makes total sense..."
    show byte angrycross at jolt
    b "No! No way! I'm not-... I'm just-... I don't know!"
    show byte sad with dis
    m "Possession. That's what this is. It was {b}you{/b} on that data drive. When I touched it-..."
    m "He captured one. Used {i}himself{/i} to Ascend it. Kept it to study. That {i}stupid asshole...{/i}"
    show byte thinking with dis
    b "No, no that's not what this is-"
    m "If you're not a Demon, what else could you be? [mc] and I studied how it works. In {b}great{/b} fucking depth."
    show byte wat with dis
    m "Why am I-... why am I still alive?! You planning to torture me first? Brace yourself. I'll smother you with mind-dicks."
    show byte angrycross at jolt
    b "Stop! I seriously have no idea what you're talking about!" with hpunch
    show byte sad with dis
    b "I don't know what's happening either, but I'm not going to hurt you. I'm totally harmless! Totally friendly!"
    m "I can entertain a lot of fantasies. A {i}friendly{/i} Demon, though? Nah."
    show byte scared at jolt
    b "Just ask [mc]! I know he'd stick up for me!"
    show byte wat with dis
    m "Why? How do you know [mc] to begin with? Where is he?"
    show byte annoyed2 at jolt
    b "I thought {i}you{/i} were [mc]?"
    show byte wat at jolt
    m "I'm {b}Mylo!{/b} What the fuck is wrong with you?"
    show byte sadeyes with dis
    b "It's-... my memory. It's broken."
    m "Broken how?"
    show byte talkr with dis
    b "It keeps resetting. I forget things. A lot."
    show byte sad with dis
    m "...Did [mc] lobotomise you? That'd explain why you're so-... weird."
    show byte thinking with dis
    b "Not that I remember."
    show byte sad with dis
    m "I can't... I can't deal with this."
    show byte scared at jolt
    m "Get out! Get out, {b}now!{/b}"
    show byte thinking with dis
    b "I-... I can't."
    show byte wat at jolt
    m "{b}Now!{/b}" with hpunch
    show byte scared at jolt
    b "I don't think it's possible!"
    show byte wat with dis
    m "You better {b}make{/b} it possible! I'm not having any more of his magic {i}infect{/i} me!"
    show byte annoyedmouth with dis
    b "Trust me, I don't want to be inside of {b}you{/b} either."
    show byte wat with dis
    m "Where the hell even are we?"
    show byte talkl with dis
    b "This is your subconscious."
    show byte wat with dis
    m "It definitely isn't. There aren't enough dicks."
    show byte talkr with dis
    b "It might be {i}my{/i} subconscious, actually. They're kind of linked now."
    show byte wat with dis
    m "So {b}un{/b}link them."
    show byte angry at jolt
    b "What part of 'I can't' didn't you understand?"
    show byte wat2 at jolt
    m "{bt=3}Hnnnnnng!{/bt}"
    "..."
    show byte annoyedmouth with dis
    b "What are you doing?"
    show byte annoyed2 with dis
    m "Killing you. With mind bullets."
    show byte annoyed with dis
    b "Yeah, that won't work."
    show byte wat with dis
    m "Why not?! I like my brain parasite-free, so delete yourself! Do it! {b}Now!{/b} Will yourself to die like a fucking dolphin!"
    show byte angry at jolt
    b "I didn't ask for this. If I wanted to hurt you, I would've done it already."
    m "Don't fuck with my head. I have-... no idea what you're capable of."
    show byte wat with dis
    m "This doesn't make sense. If [mc] was planning to study a live Demon, he would've told me."
    show byte thinking with dis
    b "You know [mc]?"
    m "I was his acolyte. He taught me everything I know."
    show byte wat with dis
    b "Ohh... {w}and what's your name again?"
    m "Dicktits McGusset."
    show byte annoyedmouth at jolt
    b "I'm an amnesiac, not a {i}moron{/i}."
    show byte annoyed with dis
    m "Gods, it's {i}Mylo{/i}. Try not to forget this time."
    show byte wat with dis
    m "If you can't remember anything, how do you know [mc]?"
    show byte sadeyes with dis
    b "I {i}should{/i} know him. We're connected. I'm supposed to be with him, not you."
    show byte sad with dis
    m "If you Ascended through him, that might be why."
    show byte thinking with dis
    b "No. No, it's deeper than that."
    show byte sad with dis
    b "I-... I think he's my brother."
    m "...Okay, I'm gonna' pretend I didn't hear that."
    show byte wat2 at jolt
    m "Alright, listen here you little tapeworm. I need you to focus. Gather whatever brain power you still have in your borked little mind."
    show byte wat with dis
    m "{i}Think.{/i}"
    m "How did you get on that USB drive?"
    show byte wat at jolt
    "..."
    m "What was [mc] doing with you?"
    show byte wat at jolt
    "..."
    m "Where's he gone now?"
    show byte wat at jolt
    "..."
    m "Anything?"
    show byte wat at jolt
    "..."
    show byte annoyed at jolt
    b "What was your name again?"
    show byte wat at jolt
    m "You're fucking useless! Are you even listening?! {b}Where's [mc]?!{/b}" with hpunch
    show byte angrymouth at jolt
    b "How the hell should I know? I just got here!"
    show byte angry with dis
    m "I need to find him. {b}Now{/b}."
    show byte angrymouth with dis
    b "Good. Then I'm coming with you."
    show byte wat2 with dis
    m "Is that a joke? Take that idea and fuck it to death with a {i}really{/i} sharp knife."
    show byte angrycross at jolt
    b "What's the problem? We both want the same thing!"
    show byte angry with dis
    m "I don't give a virgin's hole what you want! I am {b}not{/b} having a Demon diddling my mind! I know exactly what your kind is all about!"
    show byte annoyedmouth with dis
    b "I can hardly speak for the rest of {i}my kind{/i}, can I? The only sentient being I can ever remember interacting with is {b}you{/b}. And I'll probably forget you the moment we stop talking."
    show byte wat with dis
    m "Damn right. You can forget all about me. You're the enemy."
    show byte angrymouth at jolt
    b "How?! {b}You're{/b} the one that picked me up!"
    show byte angry with dis
    m "Don't put this shit on me! Demons like you prance around pulling people's skin off then make them wear it on their head like a stupid little hat!"
    show byte angrycross at jolt
    b "What does that even mean?!"
    show byte angry with dis
    m "It means fuck off and die, you interdimensional shit stain! I've spent years trying to get as far away from [mc]'s magic as I can!"
    m "I'm-... I'm {b}not{/b} having part of it stuck inside me. Get out."
    show byte annoyedmouth with dis
    b "For the last time, I'm not going to cause any damage being trapped in your head."
    show byte sad with dis
    m "Right. Your kind are known well for their astounding honesty."
    show byte angrycross at jolt
    b "Alright, just shut up a second!"
    show byte scared with dis
    b "There's... {i}something.{/i} A place. Somewhere I've never been."
    show byte talk with dis
    m "You mean Nihilis?"
    show byte wat with dis
    b "No. It's called Charos."
    show byte sad with dis
    m "And...?"
    show byte thinking with dis
    b "And that's it. That's all I remember."
    m "You didn't feel like mentioning that before?"
    show byte angry at jolt
    b "I didn't trust you."
    m "{b}{i}Me?!{/i}{/b} You're a Demonic-... gah! Alright, fine. What's Charos supposed to be? Is that where [mc] has gone?"
    show byte thinking with dis
    b "I don't know."
    m "Then why can you remember the name?!"
    show byte sad with dis
    b "I don't know."
    m "Ugh. Great. Ed and Loken aren't going to believe this shit."
    show byte wat2 at jolt
    b "Wait! Did you say {i}Loken?{/i}"
    m "Yes? So?"
    show byte wat with dis
    b "You know him?"
    m "Do {i}you?{/i}"
    show byte thinking with dis
    b "The name feels familiar. I think he knows me."
    m "[mc] trusted you with his fuck-puppy but not me?! What the hell?! How long have you been around?!"
    show byte sad with dis
    b "Uhm. A long time, I think."
    m "That dog has some explaining to do..."
    show byte wat with dis
    m "How do I get you out?"
    show byte scared with dis
    b "We might need [mc] for that."
    show byte wat with dis
    m "Alright, then I'm gonna' find [mc], and he's gonna' cut you out. Forever. Permanently. How do we get to Charos?"
    show byte thinking with dis
    b "You think that's where [mc] has gone?"
    m "Sure. Why the fuck not. How do we get there?!"
    show byte sad with dis
    b "I don't know."
    show byte wat2 with dis
    m "Does saying that over and over make you cum or something?"
    show byte annoyedmouth with dis
    b "It's all I've got to go on, dickhead."
    show byte wat with dis
    m "You need to wake me back up. Get me out of here. Can you do that?"
    show byte talkl with dis
    b "I think I can. You ready now?"
    show byte wat with dis
    m "Yes fuck yes fuck fuck yes fuck."
    show byte annoyed2 at jolt
    b "Was that a yes, ooor...?"
    m "I hate you."
    hide byte with digiwipef
    play sound "audio/activate.ogg"
    scene bgblack with digiwipe
    stop background fadeout 2
    pause 1
    play background "audio/dark_atmos.ogg" fadein 3
    pause 2
    play sound "audio/tap_turn.ogg"
    pause .5
    play sound2 "audio/running_tap.ogg" fadein 1
    pause 2
    "Gods, when was the last time I slept?"
    scene bgmirror with dis_m
    pause 2
    "Must be near dawn now. I could get a few hours of sleep in. Maybe."
    "I never sleep long now. Too much silence. Can't stand it."
    "Really thought I'd be more comfortable being alone."
    "But it's cold without a voice in my head."
    play sound "audio/small_splash.ogg"
    scene bgmirror2 with dis_m
    pause 1
    "Splashing water in my face does little to wake me."
    play sound "audio/tap_turn.ogg"
    stop sound2 fadeout 1
    "I never expected this to be easy, I suppose."
    show bgblack with dis3
    play sound3 "audio/drone2.ogg" fadein 2
    "But there's always more work to do."
    "Everything's at stake."
    "{b}Everything.{/b}"
    play sound "boom4.ogg"
    pause .4
    play sound5 "audio/fx1.ogg" noloop
    scene bgmirrora:
        subpixel True
        xalign 0.5
        yalign 0.5
        zoom 1
        linear 8 zoom 1.05
    pause 3
    play sound4 "audio/ch1_end.ogg" noloop
    pause 4
    scene bgblack
    stop background fadeout 2
    stop sound3 fadeout 2
    pause 1
    show image "images/fx/chapter_end.png" as end with dis2
    pause 8
    hide image end with dissolve
    pause 1
