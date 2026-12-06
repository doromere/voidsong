# TODO: Translation updated at 2026-12-06 16:49

# game/particle_examples.rpy:62
translate russian test_particles_ae883ce8:

    # "Welcome to Immersive Particle VFX for Ren'Py!"
    "Добро пожаловать в Immersive Particle VFX для Ren'Py!"

# game/particle_examples.rpy:63
translate russian test_particles_9d8922d4:

    # "This label has a general walkthrough of the different particle features, as well as specific examples for different particle effects."
    "Эта вкладка содержит общее описание различных возможностей частиц, а также конкретные примеры разных эффектов частиц."

# game/particle_examples.rpy:64
translate russian test_particles_395e4ab4:

    # "All choices loop back around to this menu."
    "Все варианты выбора возвращаются в это меню."

# game/particle_examples.rpy:229
translate russian test_particles_image_amount_size_4e15708c:

    # "At its most basic, particle effects will have an image (for the particles), an amount of particles to display on the screen, and a particle_size for the size of the image."
    "В самом базовом случае эффект частиц включает изображение (для частиц), количество частиц, отображаемых на экране, и particle_size для размера изображения."

# game/particle_examples.rpy:231
translate russian test_particles_image_amount_size_e6e84fa4:

    # "We'll show particles on top of this backdrop to make them easier to see."
    "Мы покажетем частицы поверх этого фона, чтобы их было легче увидеть."

# game/particle_examples.rpy:233
translate russian test_particles_image_amount_size_9fe2c23a:

    # "This example uses the \"npckc_leaf_birch_2\" image, set to be 50x50 pixels in size."
    "Этот пример использует изображение \"npckc_leaf_birch_2\", заданное размером 50x50 пикселей."

# game/particle_examples.rpy:234
translate russian test_particles_image_amount_size_cbcea97f:

    # "So, {b}particle_size=50{/b}. This means the particles spawn 50 pixels off the edge of the particle area before they start moving."
    "Таким образом, {b}particle_size=50{/b}. Это значит, что частицы появляются за 50 пикселей за пределами области частиц, прежде чем начинают движение."

# game/particle_examples.rpy:235
translate russian test_particles_image_amount_size_a01588ec:

    # "{b}amount=10{/b}, which means there are 10 particles on the screen. Feel free to count them!"
    "{b}amount=10{/b}, что значит, что на экране 10 частиц. Не стесняйтесь их пересчитать!"

# game/particle_examples.rpy:237
translate russian test_particles_image_amount_size_2698c074:

    # "If we increase the count to 100, you'll see significantly more particles."
    "Если мы увеличим количество до 100, вы увидите значительно больше частиц."

# game/particle_examples.rpy:239
translate russian test_particles_image_amount_size_a896d8c6:

    # "If we set particle_size to 0, you'll notice that the particles spawn inside the particle area now, rather than \"offscreen\"."
    "Если задать particle_size равным 0, вы заметите, что частицы теперь появляются внутри области частиц, а не \"за экраном\"."

# game/particle_examples.rpy:244
translate russian test_particles_image_amount_size_c2844985:

    # "Instead of just one image, you can also provide ImmersiveParticles with a list of images. It will randomly select one of the images for every new particle."
    "Вместо одного изображения можно также передать ImmersiveParticles список изображений. Он будет случайно выбирать одно из изображений для каждой новой частицы."

# game/particle_examples.rpy:245
translate russian test_particles_image_amount_size_1e85f3c4:

    # "Note that more particle images takes up more memory than just having one particle image. So, for very small background images, it's usually more performant to just use one particle image."
    "Обратите внимание, что большее количество изображений частиц требует больше памяти, чем одно изображение. Поэтому для очень маленьких фоновых изображений обычно эффективнее использовать одно изображение частиц."

# game/particle_examples.rpy:248
translate russian test_particles_image_amount_size_80b4fe87:

    # "You can also provide animated images as a particle, including ATL animations with randomness."
    "Можно также передавать анимированные изображения в качестве частиц, включая ATL-анимации со случайностью."

# game/particle_examples.rpy:249
translate russian test_particles_image_amount_size_a7642bcc:

    # "Animated particles are more costly to render than non-animated particles, so it's best used for particles closer to the foreground, and you can have a larger number of smaller static particles in the background."
    "Анимированные частицы требуют дороже отрисовки, чем неанимированные, поэтому лучше их использовать для частиц, ближе к переднему плану, а в фоне можно размещать большее количество мелких статичных частиц."

# game/particle_examples.rpy:250
translate russian test_particles_image_amount_size_70951fe0:

    # "That's all for this walkthrough!"
    "Это всё из этого обзора!"

# game/particle_examples.rpy:255
translate russian test_particles_speed_0751f1c4:

    # "When particles are on-screen, they're generally moving in some direction or another."
    "Когда частицы на экране, они обычно движутся в каком-то направлении."

# game/particle_examples.rpy:256
translate russian test_particles_speed_6816a49a:

    # "You can specify what this direction is with the various speed parameters. First, we'll look at {b}xspeed{/b} and {b}yspeed{/b}, which specify how fast the particles move in the x and y directions, respectively."
    "Вы можете задать это направление с помощью различных параметров скорости. Сначала мы посмотрим на {b}xspeed{/b} и {b}yspeed{/b}, которые задают скорость движения частиц по направлениям x и y соответственно."

# game/particle_examples.rpy:259
translate russian test_particles_speed_71854af3:

    # "These particles have xspeed=0 and yspeed=200. That means they're falling 200 pixels per second straight down."
    "У этих частиц xspeed=0 и yspeed=200. Это значит, что они падают вниз со скоростью 200 пикселей в секунду."

# game/particle_examples.rpy:262
translate russian test_particles_speed_78c33fe1:

    # "If we change xspeed to 200, the particles will also move 200 pixels to the right every second. Combined with yspeed=200, this means the particles are moving diagonally down and right."
    "Если мы изменим xspeed на 200, частицы будут также двигаться вправо на 200 пикселей в секунду. В сочетании с yspeed=200 это значит, что частицы движутся по диагонали вниз и вправо."

# game/particle_examples.rpy:265
translate russian test_particles_speed_44cebd5f:

    # "You can use negative speeds also. Negative yspeed moves particles up, and negative xspeed moves particles to the left."
    "Можно использовать и отрицательные скорости. Отрицательный yspeed двигает частицы вверх, а отрицательный xspeed — влево."

# game/particle_examples.rpy:266
translate russian test_particles_speed_db668bb8:

    # "But, having just one speed is pretty uninteresting and unrealistic for a lot of effects. So, you can provide a range of speeds instead by passing in two numbers."
    "Но одно значение скорости довольно неинтересно и нереалистично для многих эффектов. Поэтому можно передавать диапазон скоростей, указав два числа."

# game/particle_examples.rpy:269
translate russian test_particles_speed_2fef01c6:

    # "For example, these particles have a yspeed of 200, and {b}xspeed=(-100, 100){/b}. This means that all the particles are falling down at 200 pixels per second, but the xspeed is chosen randomly between -100 and 100."
    "Например, у этих частиц yspeed равен 200, а {b}xspeed=(-100, 100){/b}. Это значит, что все частицы падают вниз со скоростью 200 пикселей в секунду, но xspeed выбирается случайно в диапазоне от -100 до 100."

# game/particle_examples.rpy:270
translate russian test_particles_speed_31dfe0ad:

    # "It can be *any* value within those ranges - including zero. So, some particles will fall more to the left, some more to the right, and some straight down."
    "Это может быть *любое* значение в этих пределах — включая ноль. Поэтому некоторые частицы будут падать больше влево, некоторые — больше вправо, а некоторые — строго вниз."

# game/particle_examples.rpy:273
translate russian test_particles_speed_214e441b:

    # "If we also set {b}yspeed=(150, 250){/b}, we get a lot of variation in falling speeds and horizontal movement."
    "Если мы также зададим {b}yspeed=(150, 250){/b}, получится большое разнообразие скоростей падения и горизонтального движения."

# game/particle_examples.rpy:276
translate russian test_particles_speed_86d00606:

    # "Particles also have {b}yacceleration{/b} and {b}xacceleration{/b}. Positive numbers will speed a particle up in the direction it's travelling, and negative numbers will slow it down."
    "У частиц также есть {b}yacceleration{/b} и {b}xacceleration{/b}. Положительные числа увеличивают скорость частицы в направлении её движения, а отрицательные — замедляют её."

# game/particle_examples.rpy:279
translate russian test_particles_speed_12a5a61c:

    # "For this base particles class, negative acceleration is capped so that particles will always get to the other side of the area before their speed hits 0."
    "Для этого базового класса частиц отрицательное ускорение ограничено так, что частицы всегда достигают противоположной стороны области, прежде чем их скорость падает до 0."

# game/particle_examples.rpy:282
translate russian test_particles_speed_c3011938:

    # "This is true even for very high negative acceleration values, and for particles going at different speeds."
    "Это верно даже для очень больших значений отрицательного ускорения и для частиц, движущихся с разными скоростями."

# game/particle_examples.rpy:285
translate russian test_particles_speed_028edca7:

    # "Besides xspeed and yspeed, you can also specify how fast particles are going using {b}velocity{/b} and {b}angle{/b}."
    "Помимо xspeed и yspeed, можно также задавать скорость частиц с помощью {b}velocity{/b} и {b}angle{/b}."

# game/particle_examples.rpy:286
translate russian test_particles_speed_d5d4b983:

    # "Here, the particles have velocity=200 and angle=180, which results in them going 200px per second straight down, like {b}yspeed=200{b} did."
    "Здесь у частиц velocity=200 и angle=180, что приводит к движению вниз на 200px в секунду, как делал {b}yspeed=200{/b}."

# game/particle_examples.rpy:289
translate russian test_particles_speed_8650f51b:

    # "The angle has 0 degrees at 12:00 (if you imagine the angle to be the hands of the clock). So, {b}angle=90{/b} will make the particles move from left to right (3:00)."
    "Угол равен 0 градусов в 12:00 (если представить угол как стрелки часов). Поэтому {b}angle=90{/b} заставит частицы двигаться слева направо (3:00)."

# game/particle_examples.rpy:292
translate russian test_particles_speed_0217b0fa:

    # "As with xspeed and yspeed, you can provide a range of values to both velocity and angle. Here, {b}angle=(100, 130){/b}."
    "Как и в случае с xspeed и yspeed, можно передавать диапазон значений и для velocity, и для angle. Здесь {b}angle=(100, 130){/b}."

# game/particle_examples.rpy:293
translate russian test_particles_speed_c64067c2:

    # "Note that this results in different movement than if we'd set xspeed and yspeed to ranges, because the velocity is constant at 200."
    "Обратите внимание, что это приводит к движению, отличному от того, что получилось бы, если бы мы задали диапазоны для xspeed и yspeed, потому что скорость постоянна и равна 200."

# game/particle_examples.rpy:296
translate russian test_particles_speed_027bd882:

    # "You can provide a range of values to velocity as well. Here, {b}velocity=(150, 250){/b} and {b}angle=125{/b}."
    "Можно также передавать диапазон значений для velocity. Здесь {b}velocity=(150, 250){/b} и {b}angle=125{/b}."

# game/particle_examples.rpy:299
translate russian test_particles_speed_e414c21c:

    # "Finally, you can also provide {b}acceleration{/b} to particles with velocity and an angle."
    "Наконец, можно передавать {b}acceleration{/b} частицам с velocity и углом."

# game/particle_examples.rpy:302
translate russian test_particles_speed_e1f0c1a1:

    # "As with xacceleration and yacceleration, positive numbers speed the particle up, and negative numbers slow it down. It will always reach the end of the screen before its speed hits 0."
    "Как и в случае с xacceleration и yacceleration, положительные числа увеличивают скорость частицы, а отрицательные — замедляют её. Она всегда достигнет конца экрана, прежде чем скорость падает до 0."

# game/particle_examples.rpy:305
translate russian test_particles_speed_a7ce7478:

    # "You can also provide xacceleration and yacceleration separately, which can result in some unique movement."
    "Можно также передавать xacceleration и yacceleration отдельно, что может привести к уникальному движению."

# game/particle_examples.rpy:306
translate russian test_particles_speed_7d35aa88:

    # "That's all for speed, velocity, and acceleration!"
    "Это всё о скорости, векторе скорости и ускорении!"

# game/particle_examples.rpy:311
translate russian test_particles_slow_fast_delay_31358953:

    # "Particles come with several properties to adjust how they get on-screen. By default, particles will spawn at a steady rate until they reach the specified amount."
    "У частиц есть несколько свойств для настройки того, как они появляются на экране. По умолчанию частицы появляются стабильным потоком, пока не достигнут заданного количества."

# game/particle_examples.rpy:314
translate russian test_particles_slow_fast_delay_02e6d663:

    # "This is what that looks like."
    "Вот как это выглядит."

# game/particle_examples.rpy:317
translate russian test_particles_slow_fast_delay_92b65863:

    # "However, at higher particle counts, and slower speeds, this can look a bit like a \"sheet\" coming down."
    "Однако при большем количестве частиц и медленных скоростях это может выглядеть как \"полоса\", падающая вниз."

# game/particle_examples.rpy:320
translate russian test_particles_slow_fast_delay_ea099c46:

    # "To fix this, there is a {b}slow_start{/b} property. It's playing now."
    "Чтобы это исправить, есть свойство {b}slow_start{/b}. Сейчас оно включено."

# game/particle_examples.rpy:321
translate russian test_particles_slow_fast_delay_7babf484:

    # "This is a number of seconds, during which the number of particles added will be gradually ramped up."
    "Это число секунд, в течение которых количество добавляемых частиц постепенно нарастает."

# game/particle_examples.rpy:322
translate russian test_particles_slow_fast_delay_a3fd741c:

    # "You can adjust this ramp with {b}slow_start_ramp{/b}. 1 is linear, and higher numbers will have a heavier bias towards starting particles near the end."
    "Эту кривую можно настроить с помощью {b}slow_start_ramp{/b}. 1 — линейная, а большие числа приводят к большему смещению к началу появления частиц ближе к концу."

# game/particle_examples.rpy:323
translate russian test_particles_slow_fast_delay_64339c44:

    # "{b}slow_start{/b} needs to be at least as long as it takes a particle to clear the screen, or else you won't see much of a difference in how it starts. If your particles seem to be coming down in a sheet, try setting {b}slow_start{/b} to a higher number."
    "{b}slow_start{/b} должен быть не меньше времени, за которое частица покидает экран, иначе вы не увидите большой разницы во времени старта. Если ваши частицы, похоже, падают полосой, попробуйте задать {b}slow_start{/b} больше."

# game/particle_examples.rpy:326
translate russian test_particles_slow_fast_delay_565cd2e7:

    # "Besides slow start and regular start, you can also instantly begin particles on-screen with {b}fast=True{/b}."
    "Помимо замедленного и обычного старта, можно также мгновенно запускать частицы на экране с помощью {b}fast=True{/b}."

# game/particle_examples.rpy:329
translate russian test_particles_slow_fast_delay_c1cf816d:

    # "Finally, if you have a small particle count, you might want to use {b}delay{/b} to prevent your particles from restarting immediately after they go offscreen (as seen here)."
    "Наконец, если у вас мало частиц, можно использовать {b}delay{/b}, чтобы частицы не перезапускались сразу после выхода за экран (как показано здесь)."

# game/particle_examples.rpy:332
translate russian test_particles_slow_fast_delay_91507b9b:

    # "With {b}delay=1.0{/b}, particles will wait a second before they get restarted."
    "С {b}delay=1.0{/b} частицы будут ждать секунду, прежде чем перезапустятся."

# game/particle_examples.rpy:333
translate russian test_particles_slow_fast_delay_ec98d7e3:

    # "And that's all for this tutorial!"
    "Это всё для этого учебника!"

# game/particle_examples.rpy:338
translate russian test_particles_distribution_29811ba2:

    # "By default, whenever the particle animation receives a range of numbers, like {b}xspeed=(-10, 10){/b}, it will pick a number within that range, and all numbers have equal likelihood of being chosen."
    "По умолчанию, когда анимация частиц получает диапазон чисел, например {b}xspeed=(-10, 10){/b}, она выбирает число внутри этого диапазона, и все числа имеют равную вероятность выбора."

# game/particle_examples.rpy:341
translate russian test_particles_distribution_c0712523:

    # "The same goes for the starting position of a particle - all possible positions are equally likely to be chosen."
    "То же самое касается начальной позиции частицы — все возможные позиции имеют равную вероятность выбора."

# game/particle_examples.rpy:342
translate russian test_particles_distribution_163d4c3c:

    # "If you want to adjust the odds certain numbers are chosen, you can use a distribution function. This is a function that receives two numbers (the upper and lower range) and returns a number in that range."
    "Если вы хотите изменить вероятности выбора определённых чисел, можно использовать функцию распределения. Это функция, которая получает два числа (верхнюю и нижнюю границу диапазона) и возвращает число в этом диапазоне."

# game/particle_examples.rpy:343
translate russian test_particles_distribution_2aa5eec6:

    # "Three functions are built-in: \"linear\", the default, weights all options equally."
    "Три функции встроены: \"linear\", по умолчанию, одинаково взвешивает все варианты."

# game/particle_examples.rpy:346
translate russian test_particles_distribution_6278b613:

    # "If you set {b}distribution=\"gaussian\"{/b}, then the starting positions in the middle will be more likely than the ones at the edges."
    "Если вы зададите {b}distribution=\"gaussian\"{/b}, то начальные позиции в центре будут более вероятны, чем по краям."

# game/particle_examples.rpy:349
translate russian test_particles_distribution_bc828448:

    # "{b}distribution=\"arcsine\"{/b} is the opposite - the starting position is more likely to be at the extremes than in the middle."
    "{b}distribution=\"arcsine\"{/b} — противоположное — начальная позиция с большей вероятностью будет находиться на крайних значениях, чем в центре."

# game/particle_examples.rpy:352
translate russian test_particles_distribution_bc6938d4:

    # "Besides supplying {b}distribution{/b} for the particle starting position, you can also provide a distribution to any of the other parameters that take ranges, such as speed, acceleration, angle, or delay."
    "Помимо передачи {b}distribution{/b} для начальной позиции частицы, можно также передать распределение для любого другого параметра, принимающего диапазоны, например скорость, ускорение, угол или delay."

# game/particle_examples.rpy:353
translate russian test_particles_distribution_69b71e67:

    # "To do so, simply pass in the distribution function or name of an existing distribution function as the third argument, after your lower and upper range."
    "Для этого просто передайте функцию распределения или имя существующей функции распределения в качестве третьего аргумента, после нижней и верхней границы."

# game/particle_examples.rpy:354
translate russian test_particles_distribution_640ade4e:

    # "So, the animation showing now has {b}xspeed=(-200, 200, \"arcsine\"){/b}. That means speeds are more likely to be 200 or -200, and less likely to be 0."
    "Таким образом, демонстрируемая сейчас анимация имеет {b}xspeed=(-200, 200, \"arcsine\"){/b}. Это значит, что скорости 200 или -200 более вероятны, а 0 — менее вероятны."

# game/particle_examples.rpy:355
translate russian test_particles_distribution_f8f8d141:

    # "The parameters unique to FlutterParticles, like {b}flutter_xtime{/b} and {b}damp_yflutter{/b} all take parameters in this format also."
    "Параметры, уникальные для FlutterParticles, такие как {b}flutter_xtime{/b} и {b}damp_yflutter{/b}, также принимают параметры в этом формате."

# game/particle_examples.rpy:356
translate russian test_particles_distribution_19e0eca3:

    # "That's all for distribution functions."
    "Это всё о функциях распределения."

# game/particle_examples.rpy:363
translate russian test_particles_start_positions_bd6937db:

    # "By default, particles only start at the edges of the screen."
    "По умолчанию частицы появляются только на краях экрана."

# game/particle_examples.rpy:366
translate russian test_particles_start_positions_4e106cbf:

    # "However, you can also provide \"origin points\" to particles, to start them at specific locations."
    "Однако можно также передать частицам \"точки возникновения\", чтобы запускать их в определённых местах."

# game/particle_examples.rpy:369
translate russian test_particles_start_positions_7a6daa56:

    # "{b}origin_points{/b} can be a list of (xpos, ypos) positions where particles can start, or you can also provide a dictionary."
    "{b}origin_points{/b} может быть список позиций (xpos, ypos), в которых частицы могут появляться, или можно передать словарь."

# game/particle_examples.rpy:373
translate russian test_particles_start_positions_d4b6b718:

    # "The dictionary takes {b}x_min{/b}, {b}x_max{/b}, {b}y_min{/b} and {b}y_max{/b} values, which are valid ranges for the particle to start in."
    "Словарь принимает значения {b}x_min{/b}, {b}x_max{/b}, {b}y_min{/b} и {b}y_max{/b}, которые являются допустимыми пределами для появления частицы."

# game/particle_examples.rpy:375
translate russian test_particles_start_positions_506a58e8:

    # "In the current example, particles can spawn in this box here."
    "В текущем примере частицы могут появляться в этом прямоугольнике."

# game/particle_examples.rpy:380
translate russian test_particles_start_positions_45ba2afe:

    # "You can also provide a distribution function to the dictionary, or a function where you'll do the math yourself on where to place particles."
    "Можно также передать функции распределения в словарь, или функцию, в которой вы сами вычислите, где размещать частицы."

# game/particle_examples.rpy:383
translate russian test_particles_start_positions_38a255c7:

    # "The origin points dictionary can also be provided a {b}hotspots{/b} key, which takes a list of (x, y, width, height) tuples."
    "В словарь точек возникновения можно также передать ключ {b}hotspots{/b}, который принимает список кортежей (x, y, width, height)."

# game/particle_examples.rpy:389
translate russian test_particles_start_positions_3a2462cb:

    # "These hotspots act like miniature particle areas, though new particles will be distributed across the particle areas. The odds are higher for a larger hotspot to get a new particle."
    "Эти точки интереса действуют как миниатюрные области частиц, при этом новые частицы распределяются по областям частиц. Вероятность появления новой частицы в более крупной точке интереса выше."

# game/particle_examples.rpy:395
translate russian test_particles_start_positions_42d77481:

    # "Another property related to start positions is {b}position_variance{/b}."
    "Ещё одно свойство, связанное с начальными позициями, — {b}position_variance{/b}."

# game/particle_examples.rpy:396
translate russian test_particles_start_positions_64bb12e2:

    # "This is a good property to use for very high particle amounts, and fast speeds, when multiple particles may need to spawn on the same update cycle."
    "Это полезное свойство для очень большого количества частиц и быстрой скорости, когда несколько частиц могут появляться в одном цикле обновления."

# game/particle_examples.rpy:397
translate russian test_particles_start_positions_84a8abaa:

    # "{b}position_variance{/b} will slightly adjust the starting position of particles so they're not all starting exactly lined up at the edge of the particle area. It takes a number of seconds to \"rewind\" the animation to give it a slightly offset starting position."
    "{b}position_variance{/b} немного изменяет начальную позицию частиц, чтобы они не все начинали строго выстроенно на краю области частиц. Оно берёт число секунд для \"отката\" анимации, чтобы дать ей немного смещённую начальную позицию."

# game/particle_examples.rpy:398
translate russian test_particles_start_positions_62ab9e22:

    # "The rewind time is randomized between 0 and {b}position_variance{/b} seconds."
    "Время отката случайно выбирается в диапазоне от 0 до {b}position_variance{/b} секунд."

# game/particle_examples.rpy:402
translate russian test_particles_start_positions_73a167db:

    # "Occasionally, you may need to use {b}force_direction{/b} to determine which direction particles should primarily be falling from."
    "Иногда может понадобиться использовать {b}force_direction{/b}, чтобы определить, из какого направления частицы должны преимущественно падать."

# game/particle_examples.rpy:406
translate russian test_particles_start_positions_17ea0f2c:

    # "Generally, the animation will automatically determine the primary direction of particles based on their speeds. This influences which edge the particles spawn from when fast=False."
    "Обычно анимация автоматически определяет основное направление частиц на основе их скоростей. Это влияет на край, с которого частицы появляются при fast=False."

# game/particle_examples.rpy:407
translate russian test_particles_start_positions_2cfc12f1:

    # "However, if the particles are not coming from the direction you want, you can force it with {b}force_direction=\"vertical\"{/b} or {b}force_direction=\"horizontal\"{/b}."
    "Однако, если частицы идут не из нужного вам направления, можно заставить это с помощью {b}force_direction=\"vertical\"{/b} или {b}force_direction=\"horizontal\"{/b}."

# game/particle_examples.rpy:410
translate russian test_particles_start_positions_c0d8dc05:

    # "Finally, there's a property called {b}enter_exit_from_sides{/b}. This is useful if you're using multiple particle animations for layering an effect, and you don't want particles to spawn in or out from the sides of the animation."
    "Наконец, есть свойство {b}enter_exit_from_sides{/b}. Оно полезно, если вы используете несколько анимаций частиц для наслоения эффекта и не хотите, чтобы частицы появлялись или исчезали с боковой части анимации."

# game/particle_examples.rpy:411
translate russian test_particles_start_positions_470ce5ee:

    # "We'll remove the cropped sides of the backdrop to demonstrate. Here's the default setting, where particles can spawn in and out from the edges."
    "Мы уберём обрезанные стороны фона, чтобы продемонстрировать. Вот настройка по умолчанию, где частицы могут появляться и исчезать с краёв."

# game/particle_examples.rpy:415
translate russian test_particles_start_positions_23aa14d2:

    # "This version of the animation will not spawn or despawn from the sides. It always waits to clear the top/bottom edge (because this is a vertical animation - if it was horizontal, the opposite would be true). You can see this leaves a gap."
    "Эта версия анимации не появляется и не исчезает с боков. Она всегда ждёт очистки верхнего/нижнего края (поскольку это вертикальная анимация — если бы она была горизонтальной, было бы наоборот). Вы можете видеть, что это оставляет зазор."

# game/particle_examples.rpy:419
translate russian test_particles_start_positions_31a1268d:

    # "Normally you wouldn't want this setting, unless your particles are mostly falling straight down and you have this animation on-screen where the sides are visible (so it would be jarring to have a particle appear or disappear suddenly)."
    "Обычно этот параметр не нужен, если ваши частицы в основном падают строго вниз и эта анимация находится на экране, где видны стороны (так было бы резко, если бы частица внезапно появлялась или исчезала)."

# game/particle_examples.rpy:420
translate russian test_particles_start_positions_59ec49dd:

    # "That's all for this tutorial on starting positions."
    "Это всё для этого учебника по позициям возникновения."

# game/particle_examples.rpy:427
translate russian test_particles_masks_static_a32d4953:

    # "Sometimes you may want your particles to fade in or out at the edges instead of appearing from \"offscreen\" or in a particular spawn location."
    "Иногда вы можете хотеть, чтобы частицы появлялись или исчезали на краях вместо появления \"за экраном\" или в определённой точке возникновения."

# game/particle_examples.rpy:430
translate russian test_particles_masks_static_13b248f4:

    # "You can do so with {b}mask_borders{/b} and {b}circular_mask{/b}. This animation has {b}mask_borders=(0, 150){/b}, so the left/right borders are 0 and the top/right 150."
    "Можно сделать это с помощью {b}mask_borders{/b} и {b}circular_mask{/b}. У этой анимации {b}mask_borders=(0, 150){/b}, так что левый/правый край — 0, а верхний/нижний — 150."

# game/particle_examples.rpy:431
translate russian test_particles_masks_static_26c17a55:

    # "That means the top/bottom 150 pixels have a mask applied to make particles fade in and out."
    "Это значит, что верхние/нижние 150 пикселей имеют mask, применяемый для появления и исчезания частиц."

# game/particle_examples.rpy:434
translate russian test_particles_masks_static_be4c9981:

    # "With {b}circular_mask=True{/b} and {b}mask_borders=150{/b}, the mask becomes circular in shape."
    "С {b}circular_mask=True{/b} и {b}mask_borders=150{/b} mask становится круглой формы."

# game/particle_examples.rpy:436
translate russian test_particles_masks_static_1eb2a9c9:

    # "Another feature of these particles is that you can automatically create static images alongside the usual particle animation. You can use the configuration values at the top of this file to adjust the default behaviour."
    "Ещё одна особенность этих частиц — можно автоматически создавать статичные изображения вместе с обычной анимацией частиц. Можно использовать значения конфигурации в начале этого файла, чтобы настроить поведение по умолчанию."

# game/particle_examples.rpy:438
translate russian test_particles_masks_static_16ce9984:

    # "You can also override any of the defaults. For this animation, it will simply freeze when we turn on {b}test_particles_off{/b}. This is because it has the properties {b}create_static=True{/b} and {b}static_condition=\"test_particles_off\"{/b}."
    "Можно также переопределить любое из значений по умолчанию. Для этой анимации она просто замораживается, когда мы включаем {b}test_particles_off{/b}. Это потому, что у неё есть свойства {b}create_static=True{/b} и {b}static_condition=\"test_particles_off\"{/b}."

# game/particle_examples.rpy:439
translate russian test_particles_masks_static_78df6ade:

    # "You might notice, though, that this also froze all the rotating particles in the exact same position. We can fix this with {b}num_frames{/b} and {b}frame_time_range{/b}."
    "Однако вы можете заметить, что это также заморозило все вращающиеся частицы в абсолютно одинаковой позиции. Это можно исправить с помощью {b}num_frames{/b} и {b}frame_time_range{/b}."

# game/particle_examples.rpy:442
translate russian test_particles_masks_static_93a3b4c7:

    # "{b}num_frames{/b} is the number of distinct \"frames\" we want to capture in the static version. Lower numbers are easier on calculation, but it's static, so higher numbers shouldn't noticeably impact performance. We'll go with {b}num_frames=6{/b}."
    "{b}num_frames{/b} — это количество отдельных \"кадров\", которые мы хотим захватить в статической версии. Меньшие числа легче для вычислений, но это статичная картина, поэтому большие числа не должны заметно влиять на производительность. Мы возьмём {b}num_frames=6{/b}."

# game/particle_examples.rpy:443
translate russian test_particles_masks_static_04d6e7d5:

    # "{b}frame_time_range{/b} is the time period during which those frames are captured. If you have an actual frame-by-frame animation, this would be the total time it takes until the animation loops, e.g. (0.0, 0.6)."
    "{b}frame_time_range{/b} — это период времени, в котором эти кадры захватываются. Если у вас есть реальная поразрядная анимация, это было бы общее время до цикла анимации, например (0.0, 0.6)."

# game/particle_examples.rpy:444
translate russian test_particles_masks_static_8298dc55:

    # "Here, the animations tend to be around 3-6 seconds, so we'll go with {b}frame_time_range=(0.0, 3.0){/b}."
    "Здесь анимации обычно занимают около 3-6 секунд, поэтому мы возьмём {b}frame_time_range=(0.0, 3.0){/b}."

# game/particle_examples.rpy:445
translate russian test_particles_masks_static_f56765b2:

    # "You might want to set the lower range higher than 0 for some animations, such as animations which fade in and out, so you don't capture frames of the animation when it's invisible."
    "Для некоторых анимаций, например для тех, которые появляются и исчезают, стоит задать нижнюю границу выше 0, чтобы не захватывать кадры анимации, когда она невидима."

# game/particle_examples.rpy:447
translate russian test_particles_masks_static_d0a9cbac:

    # "If you want, you can also provide ImmersiveParticles with a specific image to use if the condition is fulfilled with {b}static_displayable{/b} e.g. {b}static_displayable=Null(){/b} or {b}static_displayable=\"static_petal_image\"{/b}"
    "Если хотите, можно также передать ImmersiveParticles конкретное изображение для использования при выполнении условия с помощью {b}static_displayable{/b}, например {b}static_displayable=Null(){/b} или {b}static_displayable=\"static_petal_image\"{/b}"

# game/particle_examples.rpy:451
translate russian test_particles_masks_static_1eae796c:

    # "This image will just show one giant petal if the static condition is True."
    "Это изображение просто покажет один гигантский лепесток, если статическое условие истинно."

# game/particle_examples.rpy:453
translate russian test_particles_masks_static_c2b7b91f:

    # "That's all for masks and static images!"
    "Это всё о mask и статичных изображениях!"

# game/particle_examples.rpy:460
translate russian test_flutter_particles_6bc96b72:

    # "This tool also comes with two new particle kinds, built off of the base ImmersiveParticles class. The first is FlutterParticles."
    "Этот инструмент также поставляется с двумя новыми видами частиц, построенными на основе базового класса ImmersiveParticles. Первым являются FlutterParticles."

# game/particle_examples.rpy:461
translate russian test_flutter_particles_429594ab:

    # "As you can see, they come with additional movement options that make particles flutter back and forth on a sine curve."
    "Как вы можете видеть, у них есть дополнительные опции движения, которые заставляют частицы колебаться взад-вперёд по синусоиде."

# game/particle_examples.rpy:465
translate russian test_flutter_particles_51c5f793:

    # "To define the flutter movement, there are several properties. First is {b}flutter_width{/b} and {b}flutter_height{/b}, which specify the width/height of the fluttering motion."
    "Чтобы определить движение колебания, есть несколько свойств. Первое — {b}flutter_width{/b} и {b}flutter_height{/b}, которые задают ширину/высоту колебательного движения."

# game/particle_examples.rpy:466
translate russian test_flutter_particles_0dfb833d:

    # "Here, it's represented by the red box. You can see all particles flutter back and forth within this area."
    "Здесь оно представлено красным прямоугольником. Вы можете видеть, как все частицы колышутся взад-вперёд в этой области."

# game/particle_examples.rpy:469
translate russian test_flutter_particles_1c16a5cf:

    # "You can adjust how fast it goes back and forth with {b}flutter_xtime{/b} and {b}flutter_ytime{/b}. Here it's set to {b}flutter_xtime=3.0{/b}, so it takes 3 seconds to go back and forth and return to the center."
    "Скорость взад-вперёд можно настроить с помощью {b}flutter_xtime{/b} и {b}flutter_ytime{/b}. Здесь задано {b}flutter_xtime=3.0{/b}, поэтому на движение взад-вперёд и возвращение в центр уходит 3 секунды."

# game/particle_examples.rpy:472
translate russian test_flutter_particles_3f4f515e:

    # "Smaller numbers, like 1.0, make it go back and forth much more quickly."
    "Меньшие числа, например 1.0, делают движение взад-вперёд намного быстрее."

# game/particle_examples.rpy:475
translate russian test_flutter_particles_4bfd690b:

    # "As with most movement properties, flutter_width/height and flutter_x/y_time all take a range of numbers, or a range of numbers + a distribution function."
    "Как и для большинства параметров движения, flutter_width/height и flutter_x/y_time принимают либо диапазон чисел, либо диапазон чисел + функцию распределения."

# game/particle_examples.rpy:479
translate russian test_flutter_particles_c9d4a2e1:

    # "There is also {b}damp_xflutter{/b} and {b}damp_yflutter{/b}, which can dampen fluttering motion over time, or un-dampen it. Positive numbers (0.0-1.0) mean the particle flutters less over time - 1.0 means zero fluttering at the end."
    "Есть также {b}damp_xflutter{/b} и {b}damp_yflutter{/b}, которые могут подавлять колебательное движение со временем или отключать это подавление. Положительные числа (0.0-1.0) означают, что частица колышется со временем всё меньше — 1.0 значит нулевое колебание в конце."

# game/particle_examples.rpy:483
translate russian test_flutter_particles_10a2b394:

    # "And negative numbers (-1.0-0.0) mean the particle starts off with less fluttering and flutters more as it falls. {b}damp_xflutter=-0.8{/b} seen here means the particle flutters only 20%% of its usual amount at the start."
    "А отрицательные числа (-1.0-0.0) означают, что частица начинает с меньшим колебанием и колышется больше по мере падения. {b}damp_xflutter=-0.8{/b}, как видно здесь, значит, что частица на старте колышется только 20%% от обычного объёма."

# game/particle_examples.rpy:487
translate russian test_flutter_particles_ef8c9d4e:

    # "The flutter xtime and ytime also have acceleration and deceleration via {b}flutter_xacceleration{/b} and {b}flutter_yacceleration{/b}. Positive numbers increase the time it takes to complete a flutter cycle."
    "Колебание xtime и ytime также имеет ускорение и замедление через {b}flutter_xacceleration{/b} и {b}flutter_yacceleration{/b}. Положительные числа увеличивают время, необходимое для завершения цикла колебания."

# game/particle_examples.rpy:490
translate russian test_flutter_particles_2a2764cc:

    # "On the other hand, negative numbers will decrease the time it takes to complete a flutter cycle, which has the effect of \"speeding up\" the fluttering motion over time."
    "С другой стороны, отрицательные числа уменьшают время, необходимое для завершения цикла колебания, что эффективно \"ускоряет\" колебание со временем."

# game/particle_examples.rpy:496
translate russian test_flutter_particles_6037b1fb:

    # "Flutter particles also have a special property \"start_anywhere\", which will let particles spawn in anywhere on the screen."
    "Частицы колебания также имеют особое свойство \"start_anywhere\", которое позволяет частицам появляться где угодно на экране."

# game/particle_examples.rpy:497
translate russian test_flutter_particles_20e2c4e6:

    # "If you use this property, may also want to provide a {b}lifetime{/b} so the particles can be replaced when the lifetime is up."
    "Если вы используете это свойство, возможно, также стоит задать {b}lifetime{/b}, чтобы частицы могли заменяться при истечении времени жизни."

# game/particle_examples.rpy:498
translate russian test_flutter_particles_dea2fdbf:

    # "This is great for effects that fade in and out, such as fireflies."
    "Это отлично подходит для эффектов, которые появляются и исчезают, например для светлячков."

# game/particle_examples.rpy:499
translate russian test_flutter_particles_a5276c8a:

    # "And that's all for flutter particles!"
    "Это всё о частицах колебания!"

# game/particle_examples.rpy:507
translate russian test_perspective_particles_2be729bf:

    # "The third particle animation variant is called PerspectiveParticles. It creates particles in \"stages\", so they look like they get farther away the higher the ypos."
    "Третий вариант анимации частиц называется PerspectiveParticles. Он создаёт частицы \"ступенями\", так что они выглядят отдаляющимися по мере роста ypos."

# game/particle_examples.rpy:510
translate russian test_perspective_particles_5e01a278:

    # "For example, this animation has {b}stages=2{/b}. The min_scale is set to 0.25, and the max_scale to 0.75, so the particles appear at 25%% size on the top half, and 75%% size on the bottom half."
    "Например, у этой анимации {b}stages=2{/b}. min_scale задан как 0.25, а max_scale — 0.75, так что частицы появляются размером 25%% в верхней половине и 75%% в нижней половине."

# game/particle_examples.rpy:512
translate russian test_perspective_particles_7ac17b21:

    # "For perspective particles, you need to provide a {b}lifetime{/b} for how long the particle should be on screen before it disappears. This animation has 6 frames at 0.04s apiece, so its lifetime is 0.04*6=0.24"
    "Для перспективных частиц нужно задать {b}lifetime{/b} — как долго частица должна быть на экране до исчезновения. У этой анимации 6 кадров по 0.04 секунды, поэтому её lifetime равен 0.04*6=0.24."

# game/particle_examples.rpy:515
translate russian test_perspective_particles_0a7db37b:

    # "You may also want to set {b}distribute_fast_start{/b} to 0.24 (the length of the animation) to ensure that particles do not all begin on the same animation frame, as seen here."
    "Можно также задать {b}distribute_fast_start{/b} равным 0.24 (длине анимации), чтобы частицы не начинали все с одного кадра анимации, как видно здесь."

# game/particle_examples.rpy:519
translate russian test_perspective_particles_c986653f:

    # "You should also set num_frames if you're going to use static versions of these particles, to make sure the particles do not freeze on the same frame. Here, {b}num_frames=6{/b}."
    "Если вы будете использовать статичные версии этих частиц, также стоит задать num_frames, чтобы частицы не застыли на одном кадре. Здесь {b}num_frames=6{/b}."

# game/particle_examples.rpy:521
translate russian test_perspective_particles_502b8af1:

    # "You don't have to provide {b}frame_time_range{/b} if the particle's lifetime or distribute_fast_start number can be used instead. Otherwise, it works as described earlier."
    "Не обязательно задавать {b}frame_time_range{/b}, если можно использовать lifetime или distribute_fast_start частицы. В противном случае он работает, как описано ранее."

# game/particle_examples.rpy:524
translate russian test_perspective_particles_007b2a48:

    # "Perspective particles can also be provided {b}origin_points{/b} as described earlier."
    "Перспективным частицам также можно передать {b}origin_points{/b}, как описано ранее."

# game/particle_examples.rpy:530
translate russian test_perspective_particles_cc01bb59:

    # "Though, you may find the {b}hotspots{/b} key for an {b}origin_points{/b} dictionary the most helpful. The height of the particle area for size distribution will be automatically calculated based on the hotspot areas."
    "Однако ключ {b}hotspots{/b} для словаря {b}origin_points{/b} может оказаться наиболее полезным. Высота области частиц для распределения размера будет автоматически рассчитываться на основе областей точек интереса."

# game/particle_examples.rpy:537
translate russian test_perspective_particles_8ea70dc5:

    # "This means you can use the image location picker to select areas where your particles will spawn, which will allow you to avoid obstacles like trees or fences in your foreground without cutting them out in an image editor."
    "Это значит, что можно использовать выбор location изображения, чтобы выбрать области, где будут появляться частицы, что позволит избежать препятствий, вроде деревьев или заборов на переднем плане, не вырезая их в редакторе изображений."

# game/particle_examples.rpy:538
translate russian test_perspective_particles_0b2037b0:

    # "And that's all for perspective particles! They're best used with animations like the rain splashes to add some depth to your background animations."
    "Это всё о перспективных частицах! Они лучше всего подходят для анимаций вроде всплесков дождя, чтобы добавить глубину вашим фоновым анимациям."

# game/particle_examples.rpy:598
translate russian test_particles_snow_967ea8db:

    # "Here is a snow example. It's made up of multiple layers that we'll look at one by one."
    "Вот пример снегопада. Он состоит из нескольких слоёв, которые мы посмотрим по порядку."

# game/particle_examples.rpy:599
translate russian test_particles_snow_d11710b9:

    # "Adding some flutter_width will help the snow movement look more natural."
    "Добавление flutter_width поможет движению снега выглядеть более естественно."

# game/particle_examples.rpy:603
translate russian test_particles_snow_801b76f5:

    # "First, the background layer. This should be made up of the smallest particles, falling at the slowest speeds."
    "Сначала — задний слой. Он должен состоять из самых мелких частиц, падающих с наименьшей скоростью."

# game/particle_examples.rpy:604
translate russian test_particles_snow_39d04821:

    # "It's also good if you use the masking tools or foreground elements to prevent the snow from falling all the way to the bottom of the screen."
    "Также хорошо, если вы используете инструменты маскирования или элементы переднего плана, чтобы не дать снегу падать прямо до нижнего края экрана."

# game/particle_examples.rpy:605
translate russian test_particles_snow_dc06ab24:

    # "This is to give the impression that it's positioned farther back, and hitting the ground off in the distance."
    "Это создаёт впечатление, что он расположен дальше назад и падает на землю вдалеке."

# game/particle_examples.rpy:608
translate russian test_particles_snow_8d67a8a7:

    # "Next is the midground layer. These particles fall a bit faster, and disappear a bit later than the background particles."
    "Далее — слой среднего плана. Эти частицы падают немного быстрее и исчезают немного позже частиц заднего плана."

# game/particle_examples.rpy:611
translate russian test_particles_snow_72dfe34f:

    # "Next is a second midground layer, with the fastest particles yet."
    "Далее — второй слой среднего плана, с самыми быстрыми частицами."

# game/particle_examples.rpy:614
translate russian test_particles_snow_f9b7b856:

    # "And finally, the foreground. This layer only has a few particles, with start times on a delay."
    "И, наконец, передний план. В этом слое всего несколько частиц, со временем старта с задержкой."

# game/particle_examples.rpy:615
translate russian test_particles_snow_95ec653c:

    # "Its particles are the biggest and closest to the camera, and they have some ATL applied to them for added interest."
    "Его частицы — самые большие и ближайшие к камере, и на них применены некоторые ATL для дополнительного интереса."

# game/particle_examples.rpy:681
translate russian test_particles_campfire_c4e28171:

    # "Here we have a mock campfire."
    "Здесь у нас макет костра."

# game/particle_examples.rpy:685
translate russian test_particles_campfire_c2ec88af:

    # "It uses three different effects. First, there's the smoke. It's actually made up of the snow particles! Just really, really transparent."
    "Он использует три разных эффекта. Сначала дым. Он, на самом деле, состоит из частиц снега! Только очень-очень прозрачный."

# game/particle_examples.rpy:690
translate russian test_particles_campfire_304eb3dc:

    # "If we turn up the opacity, you can see what's happening a bit more clearly."
    "Если мы увеличим непрозрачность, вы сможете немного яснее видеть, что происходит."

# game/particle_examples.rpy:691
translate russian test_particles_campfire_c436cb14:

    # "There are 500 particles, in fact. Because they're so transparent, when they stack up, they create interesting shapes."
    "Фактически, здесь 500 частиц. Поскольку они очень прозрачные, когда они накладываются, они создают интересные формы."

# game/particle_examples.rpy:695
translate russian test_particles_campfire_0abc0efe:

    # "In particular, these particles have a very low yacceleration so that they slow down as they rise. They also have three origin points behind the campfire image."
    "В частности, у этих частиц очень низкое yacceleration, поэтому они замедляются по мере подъёма. У них также есть три точки возникновения за образом костра."

# game/particle_examples.rpy:698
translate russian test_particles_campfire_41fea14f:

    # "Next are the sparks. These are fast moving flutter particles that come in shades of yellow and orange - recoloured from the included dust particles."
    "Далее — искры. Это быстро движущиеся колебательные частицы, которые бывают оттенков жёлтого и оранжевого — перекрашенные из входящих частиц пыли."

# game/particle_examples.rpy:699
translate russian test_particles_campfire_455ed10f:

    # "It has a single origin point behind the campfire and includes some fluttering motion that's undampened over time. They have positive yacceleration to move faster over time."
    "У них одна точка возникновения за костром и включено колебательное движение, которое не подавляется со временем. У них положительное yacceleration, чтобы со временем двигаться быстрее."

# game/particle_examples.rpy:702
translate russian test_particles_campfire_d2671b50:

    # "Finally, the glowing campfire uses matrixcolor to tint the colour between reds and yellows in a flickering cycle."
    "Наконец, светящийся костёр использует matrixcolor, чтобы подкрашивать цвет между оттенками красного и жёлтого в мерцающем цикле."

# game/particle_examples.rpy:703
translate russian test_particles_campfire_9650153b:

    # "You can make a mask of your fire asset to achieve this effect and put the particles behind the flames."
    "Можно сделать mask вашего огненного ресурса, чтобы получить этот эффект, и разместить частицы позади костров."

# game/particle_examples.rpy:820
translate russian test_particles_leaves_e64d5060:

    # "Leaves benefit greatly from fluttering motion. I also suggest adding some rotation and or x/yzoom adjustments to the largest leaf images."
    "Листья сильно выигрывают от колебательного движения. Я также предлагаю добавить некоторые настройки поворота и/или x/yzoom к самым большим изображениям листьев."

# game/particle_examples.rpy:821
translate russian test_particles_leaves_9243c080:

    # "What will also elevate this effect is layering, particularly if you're able to mask out your trees to put the farthest back leaves behind some of them."
    "Что также вызовет этот эффект — это наслоение, особенно если вы сможете вырезать ваши деревья, чтобы разместить самые задние листья за некоторыми из них."

# game/particle_examples.rpy:827
translate russian test_particles_leaves_61395534:

    # "This backmost layer has the most leaves, falling the slowest. They disappear earlier, at the 'horizon line.'"
    "У самого заднего слоя больше всего листьев, падающих медленнее всего. Они исчезают раньше, на \"линии горизонта\"."

# game/particle_examples.rpy:834
translate russian test_particles_leaves_f59ce04b:

    # "These two middle layers have more leaves, falling faster."
    "Эти два слоя среднего плана имеют больше листьев, падающих быстрее."

# game/particle_examples.rpy:839
translate russian test_particles_leaves_77279d6c:

    # "And finally, the full-screen leaves cover the whole screen height."
    "А, наконец, листья на весь экран покрывают всю высоту экрана."

# game/particle_examples.rpy:901
translate russian test_particles_fireflies_23e9f23e:

    # "The key to these fireflies is in the layering."
    "Ключ к этим светлячкам — в наслоении."

# game/particle_examples.rpy:904
translate russian test_particles_fireflies_f9476bd8:

    # "Layer 1 has the smallest particles, moving the slowest, and with the highest number."
    "Слой 1 имеет самые мелкие частицы, двигающиеся медленнее всего и в наибольшем количестве."

# game/particle_examples.rpy:906
translate russian test_particles_fireflies_86bac612:

    # "Layer 2 has bigger particles, moving a bit faster, and with a lower number."
    "Слой 2 имеет более крупные частицы, двигающиеся немного быстрее и в меньшем количестве."

# game/particle_examples.rpy:908
translate russian test_particles_fireflies_1e82fe33:

    # "Layer 3 has only 2 particles, added on a delay, with the most movement."
    "Слой 3 имеет всего 2 частицы, добавленные с задержкой, с наибольшим движением."

# game/particle_examples.rpy:917
translate russian test_particles_fireflies_eda29661:

    # "Depending on your background, you can adjust the xysize of these animations also so the fireflies appear to only be at a certain height."
    "В зависимости от вашего фона, можно также настроить xysize этих анимаций, чтобы светлячки появлялись только на определённой высоте."

# game/particle_examples.rpy:958
translate russian test_particles_rain_82d59be0:

    # "For rain, it really helps if you can add rain splashes around your background."
    "Для дождя очень помогает, если вы можете добавить всплески дождя вокруг вашего фона."

# game/particle_examples.rpy:959
translate russian test_particles_rain_f8606091:

    # "Often this means mapping out rectangles where you can put the particles, or making a mask to apply to the particles so they only appear in certain areas."
    "Часто это означает разметку прямоугольников, где можно разместить частицы, или создание mask для применения к частицам, чтобы они появлялись только в определённых областях."

# game/particle_examples.rpy:960
translate russian test_particles_rain_163b918b:

    # "If you use AlphaMask, be sure to set the xysize of the splash animation to the xysize of the mask image."
    "Если вы используете AlphaMask, обязательно задайте xysize анимации всплеска равным xysize mask-изображения."

# game/particle_examples.rpy:964
translate russian test_particles_rain_69ffa3b5:

    # "Try different splash animations for different surfaces also. Some look better on wet surfaces, and others on dry or uneven surfaces."
    "Попробуйте разные анимации всплесков для разных поверхностей. Некоторые лучше смотрятся на влажных поверхностях, другие — на сухих или неровных."

# game/particle_examples.rpy:967
translate russian test_particles_rain_5b4fce1e:

    # "As per usual, layering is also helpful."
    "Как обычно, наслоение также полезно."

# game/particle_examples.rpy:970
translate russian test_particles_rain_a4d4d264:

    # "In particular, if you want heavier rain, don't just speed up the particles, but also increase the yzoom of your particle image. Otherwise, your particles will look like dotted lines."
    "В частности, если хотите более сильный дождь, не просто ускоряйте частицы, но также увеличивайте yzoom вашего изображения частиц. Иначе ваши частицы будут выглядеть как пунктирные линии."

# game/particle_examples.rpy:973
translate russian test_particles_rain_b939dcee:

    # "If you make the particle longer instead, it looks like it's motion blurred from how fast it's falling."
    "Если вместо этого сделать частицу длиннее, получится эффект, будто она расплывается от скорости падения."

# game/particle_examples.rpy:62
translate russian test_particles_ae883ce8_1:

    # "Welcome to Immersive Particle VFX for Ren'Py!"
    "Добро пожаловать в Immersive Particle VFX для Ren'Py!"

# game/particle_examples.rpy:63
translate russian test_particles_9d8922d4_1:

    # "This label has a general walkthrough of the different particle features, as well as specific examples for different particle effects."
    "Эта вкладка содержит общее описание различных возможностей частиц, а также конкретные примеры разных эффектов частиц."

# game/particle_examples.rpy:64
translate russian test_particles_395e4ab4_1:

    # "All choices loop back around to this menu."
    "Все варианты выбора возвращаются в это меню."

# game/particle_examples.rpy:229
translate russian test_particles_image_amount_size_4e15708c_1:

    # "At its most basic, particle effects will have an image (for the particles), an amount of particles to display on the screen, and a particle_size for the size of the image."
    "В самом базовом случае эффект частиц включает изображение (для частиц), количество частиц, отображаемых на экране, и particle_size для размера изображения."

# game/particle_examples.rpy:231
translate russian test_particles_image_amount_size_e6e84fa4_1:

    # "We'll show particles on top of this backdrop to make them easier to see."
    "Мы покажетем частицы поверх этого фона, чтобы их было легче увидеть."

# game/particle_examples.rpy:233
translate russian test_particles_image_amount_size_9fe2c23a_1:

    # "This example uses the \"npckc_leaf_birch_2\" image, set to be 50x50 pixels in size."
    "Этот пример использует изображение \"npckc_leaf_birch_2\", заданное размером 50x50 пикселей."

# game/particle_examples.rpy:234
translate russian test_particles_image_amount_size_cbcea97f_1:

    # "So, {b}particle_size=50{/b}. This means the particles spawn 50 pixels off the edge of the particle area before they start moving."
    "Таким образом, {b}particle_size=50{/b}. Это значит, что частицы появляются за 50 пикселей за пределами области частиц, прежде чем начинают движение."

# game/particle_examples.rpy:235
translate russian test_particles_image_amount_size_a01588ec_1:

    # "{b}amount=10{/b}, which means there are 10 particles on the screen. Feel free to count them!"
    "{b}amount=10{/b}, что значит, что на экране 10 частиц. Не стесняйтесь их пересчитать!"

# game/particle_examples.rpy:237
translate russian test_particles_image_amount_size_2698c074_1:

    # "If we increase the count to 100, you'll see significantly more particles."
    "Если мы увеличим количество до 100, вы увидите значительно больше частиц."

# game/particle_examples.rpy:239
translate russian test_particles_image_amount_size_a896d8c6_1:

    # "If we set particle_size to 0, you'll notice that the particles spawn inside the particle area now, rather than \"offscreen\"."
    "Если задать particle_size равным 0, вы заметите, что частицы теперь появляются внутри области частиц, а не \"за экраном\"."

# game/particle_examples.rpy:244
translate russian test_particles_image_amount_size_c2844985_1:

    # "Instead of just one image, you can also provide ImmersiveParticles with a list of images. It will randomly select one of the images for every new particle."
    "Вместо одного изображения можно также передать ImmersiveParticles список изображений. Он будет случайно выбирать одно из изображений для каждой новой частицы."

# game/particle_examples.rpy:245
translate russian test_particles_image_amount_size_1e85f3c4_1:

    # "Note that more particle images takes up more memory than just having one particle image. So, for very small background images, it's usually more performant to just use one particle image."
    "Обратите внимание, что большее количество изображений частиц требует больше памяти, чем одно изображение. Поэтому для очень маленьких фоновых изображений обычно эффективнее использовать одно изображение частиц."

# game/particle_examples.rpy:248
translate russian test_particles_image_amount_size_80b4fe87_1:

    # "You can also provide animated images as a particle, including ATL animations with randomness."
    "Можно также передавать анимированные изображения в качестве частиц, включая ATL-анимации со случайностью."

# game/particle_examples.rpy:249
translate russian test_particles_image_amount_size_a7642bcc_1:

    # "Animated particles are more costly to render than non-animated particles, so it's best used for particles closer to the foreground, and you can have a larger number of smaller static particles in the background."
    "Анимированные частицы требуют дороже отрисовки, чем неанимированные, поэтому лучше их использовать для частиц, ближе к переднему плану, а в фоне можно размещать большее количество мелких статичных частиц."

# game/particle_examples.rpy:250
translate russian test_particles_image_amount_size_70951fe0_1:

    # "That's all for this walkthrough!"
    "Это всё из этого обзора!"

# game/particle_examples.rpy:255
translate russian test_particles_speed_0751f1c4_1:

    # "When particles are on-screen, they're generally moving in some direction or another."
    "Когда частицы на экране, они обычно движутся в каком-то направлении."

# game/particle_examples.rpy:256
translate russian test_particles_speed_6816a49a_1:

    # "You can specify what this direction is with the various speed parameters. First, we'll look at {b}xspeed{/b} and {b}yspeed{/b}, which specify how fast the particles move in the x and y directions, respectively."
    "Вы можете задать это направление с помощью различных параметров скорости. Сначала мы посмотрим на {b}xspeed{/b} и {b}yspeed{/b}, которые задают скорость движения частиц по направлениям x и y соответственно."

# game/particle_examples.rpy:259
translate russian test_particles_speed_71854af3_1:

    # "These particles have xspeed=0 and yspeed=200. That means they're falling 200 pixels per second straight down."
    "У этих частиц xspeed=0 и yspeed=200. Это значит, что они падают вниз со скоростью 200 пикселей в секунду."

# game/particle_examples.rpy:262
translate russian test_particles_speed_78c33fe1_1:

    # "If we change xspeed to 200, the particles will also move 200 pixels to the right every second. Combined with yspeed=200, this means the particles are moving diagonally down and right."
    "Если мы изменим xspeed на 200, частицы будут также двигаться вправо на 200 пикселей в секунду. В сочетании с yspeed=200 это значит, что частицы движутся по диагонали вниз и вправо."

# game/particle_examples.rpy:265
translate russian test_particles_speed_44cebd5f_1:

    # "You can use negative speeds also. Negative yspeed moves particles up, and negative xspeed moves particles to the left."
    "Можно использовать и отрицательные скорости. Отрицательный yspeed двигает частицы вверх, а отрицательный xspeed — влево."

# game/particle_examples.rpy:266
translate russian test_particles_speed_db668bb8_1:

    # "But, having just one speed is pretty uninteresting and unrealistic for a lot of effects. So, you can provide a range of speeds instead by passing in two numbers."
    "Но одно значение скорости довольно неинтересно и нереалистично для многих эффектов. Поэтому можно передавать диапазон скоростей, указав два числа."

# game/particle_examples.rpy:269
translate russian test_particles_speed_2fef01c6_1:

    # "For example, these particles have a yspeed of 200, and {b}xspeed=(-100, 100){/b}. This means that all the particles are falling down at 200 pixels per second, but the xspeed is chosen randomly between -100 and 100."
    "Например, у этих частиц yspeed равен 200, а {b}xspeed=(-100, 100){/b}. Это значит, что все частицы падают вниз со скоростью 200 пикселей в секунду, но xspeed выбирается случайно в диапазоне от -100 до 100."

# game/particle_examples.rpy:270
translate russian test_particles_speed_31dfe0ad_1:

    # "It can be *any* value within those ranges - including zero. So, some particles will fall more to the left, some more to the right, and some straight down."
    "Это может быть *любое* значение в этих пределах — включая ноль. Поэтому некоторые частицы будут падать больше влево, некоторые — больше вправо, а некоторые — строго вниз."

# game/particle_examples.rpy:273
translate russian test_particles_speed_214e441b_1:

    # "If we also set {b}yspeed=(150, 250){/b}, we get a lot of variation in falling speeds and horizontal movement."
    "Если мы также зададим {b}yspeed=(150, 250){/b}, получится большое разнообразие скоростей падения и горизонтального движения."

# game/particle_examples.rpy:276
translate russian test_particles_speed_86d00606_1:

    # "Particles also have {b}yacceleration{/b} and {b}xacceleration{/b}. Positive numbers will speed a particle up in the direction it's travelling, and negative numbers will slow it down."
    "У частиц также есть {b}yacceleration{/b} и {b}xacceleration{/b}. Положительные числа увеличивают скорость частицы в направлении её движения, а отрицательные — замедляют её."

# game/particle_examples.rpy:279
translate russian test_particles_speed_12a5a61c_1:

    # "For this base particles class, negative acceleration is capped so that particles will always get to the other side of the area before their speed hits 0."
    "Для этого базового класса частиц отрицательное ускорение ограничено так, что частицы всегда достигают противоположной стороны области, прежде чем их скорость падает до 0."

# game/particle_examples.rpy:282
translate russian test_particles_speed_c3011938_1:

    # "This is true even for very high negative acceleration values, and for particles going at different speeds."
    "Это верно даже для очень больших значений отрицательного ускорения и для частиц, движущихся с разными скоростями."

# game/particle_examples.rpy:285
translate russian test_particles_speed_028edca7_1:

    # "Besides xspeed and yspeed, you can also specify how fast particles are going using {b}velocity{/b} and {b}angle{/b}."
    "Помимо xspeed и yspeed, можно также задавать скорость частиц с помощью {b}velocity{/b} и {b}angle{/b}."

# game/particle_examples.rpy:286
translate russian test_particles_speed_d5d4b983_1:

    # "Here, the particles have velocity=200 and angle=180, which results in them going 200px per second straight down, like {b}yspeed=200{b} did."
    "Здесь у частиц velocity=200 и angle=180, что приводит к движению вниз на 200px в секунду, как делал {b}yspeed=200{/b}."

# game/particle_examples.rpy:289
translate russian test_particles_speed_8650f51b_1:

    # "The angle has 0 degrees at 12:00 (if you imagine the angle to be the hands of the clock). So, {b}angle=90{/b} will make the particles move from left to right (3:00)."
    "Угол равен 0 градусов в 12:00 (если представить угол как стрелки часов). Поэтому {b}angle=90{/b} заставит частицы двигаться слева направо (3:00)."

# game/particle_examples.rpy:292
translate russian test_particles_speed_0217b0fa_1:

    # "As with xspeed and yspeed, you can provide a range of values to both velocity and angle. Here, {b}angle=(100, 130){/b}."
    "Как и в случае с xspeed и yspeed, можно передавать диапазон значений и для velocity, и для angle. Здесь {b}angle=(100, 130){/b}."

# game/particle_examples.rpy:293
translate russian test_particles_speed_c64067c2_1:

    # "Note that this results in different movement than if we'd set xspeed and yspeed to ranges, because the velocity is constant at 200."
    "Обратите внимание, что это приводит к движению, отличному от того, что получилось бы, если бы мы задали диапазоны для xspeed и yspeed, потому что скорость постоянна и равна 200."

# game/particle_examples.rpy:296
translate russian test_particles_speed_027bd882_1:

    # "You can provide a range of values to velocity as well. Here, {b}velocity=(150, 250){/b} and {b}angle=125{/b}."
    "Можно также передавать диапазон значений для velocity. Здесь {b}velocity=(150, 250){/b} и {b}angle=125{/b}."

# game/particle_examples.rpy:299
translate russian test_particles_speed_e414c21c_1:

    # "Finally, you can also provide {b}acceleration{/b} to particles with velocity and an angle."
    "Наконец, можно передавать {b}acceleration{/b} частицам с velocity и углом."

# game/particle_examples.rpy:302
translate russian test_particles_speed_e1f0c1a1_1:

    # "As with xacceleration and yacceleration, positive numbers speed the particle up, and negative numbers slow it down. It will always reach the end of the screen before its speed hits 0."
    "Как и в случае с xacceleration и yacceleration, положительные числа увеличивают скорость частицы, а отрицательные — замедляют её. Она всегда достигнет конца экрана, прежде чем скорость падает до 0."

# game/particle_examples.rpy:305
translate russian test_particles_speed_a7ce7478_1:

    # "You can also provide xacceleration and yacceleration separately, which can result in some unique movement."
    "Можно также передавать xacceleration и yacceleration отдельно, что может привести к уникальному движению."

# game/particle_examples.rpy:306
translate russian test_particles_speed_7d35aa88_1:

    # "That's all for speed, velocity, and acceleration!"
    "Это всё о скорости, векторе скорости и ускорении!"

# game/particle_examples.rpy:311
translate russian test_particles_slow_fast_delay_31358953_1:

    # "Particles come with several properties to adjust how they get on-screen. By default, particles will spawn at a steady rate until they reach the specified amount."
    "У частиц есть несколько свойств для настройки того, как они появляются на экране. По умолчанию частицы появляются стабильным потоком, пока не достигнут заданного количества."

# game/particle_examples.rpy:314
translate russian test_particles_slow_fast_delay_02e6d663_1:

    # "This is what that looks like."
    "Вот как это выглядит."

# game/particle_examples.rpy:317
translate russian test_particles_slow_fast_delay_92b65863_1:

    # "However, at higher particle counts, and slower speeds, this can look a bit like a \"sheet\" coming down."
    "Однако при большем количестве частиц и медленных скоростях это может выглядеть как \"полоса\", падающая вниз."

# game/particle_examples.rpy:320
translate russian test_particles_slow_fast_delay_ea099c46_1:

    # "To fix this, there is a {b}slow_start{/b} property. It's playing now."
    "Чтобы это исправить, есть свойство {b}slow_start{/b}. Сейчас оно включено."

# game/particle_examples.rpy:321
translate russian test_particles_slow_fast_delay_7babf484_1:

    # "This is a number of seconds, during which the number of particles added will be gradually ramped up."
    "Это число секунд, в течение которых количество добавляемых частиц постепенно нарастает."

# game/particle_examples.rpy:322
translate russian test_particles_slow_fast_delay_a3fd741c_1:

    # "You can adjust this ramp with {b}slow_start_ramp{/b}. 1 is linear, and higher numbers will have a heavier bias towards starting particles near the end."
    "Эту кривую можно настроить с помощью {b}slow_start_ramp{/b}. 1 — линейная, а большие числа приводят к большему смещению к началу появления частиц ближе к концу."

# game/particle_examples.rpy:323
translate russian test_particles_slow_fast_delay_64339c44_1:

    # "{b}slow_start{/b} needs to be at least as long as it takes a particle to clear the screen, or else you won't see much of a difference in how it starts. If your particles seem to be coming down in a sheet, try setting {b}slow_start{/b} to a higher number."
    "{b}slow_start{/b} должен быть не меньше времени, за которое частица покидает экран, иначе вы не увидите большой разницы во времени старта. Если ваши частицы, похоже, падают полосой, попробуйте задать {b}slow_start{/b} больше."

# game/particle_examples.rpy:326
translate russian test_particles_slow_fast_delay_565cd2e7_1:

    # "Besides slow start and regular start, you can also instantly begin particles on-screen with {b}fast=True{/b}."
    "Помимо замедленного и обычного старта, можно также мгновенно запускать частицы на экране с помощью {b}fast=True{/b}."

# game/particle_examples.rpy:329
translate russian test_particles_slow_fast_delay_c1cf816d_1:

    # "Finally, if you have a small particle count, you might want to use {b}delay{/b} to prevent your particles from restarting immediately after they go offscreen (as seen here)."
    "Наконец, если у вас мало частиц, можно использовать {b}delay{/b}, чтобы частицы не перезапускались сразу после выхода за экран (как показано здесь)."

# game/particle_examples.rpy:332
translate russian test_particles_slow_fast_delay_91507b9b_1:

    # "With {b}delay=1.0{/b}, particles will wait a second before they get restarted."
    "С {b}delay=1.0{/b} частицы будут ждать секунду, прежде чем перезапустятся."

# game/particle_examples.rpy:333
translate russian test_particles_slow_fast_delay_ec98d7e3_1:

    # "And that's all for this tutorial!"
    "Это всё для этого учебника!"

# game/particle_examples.rpy:338
translate russian test_particles_distribution_29811ba2_1:

    # "By default, whenever the particle animation receives a range of numbers, like {b}xspeed=(-10, 10){/b}, it will pick a number within that range, and all numbers have equal likelihood of being chosen."
    "По умолчанию, когда анимация частиц получает диапазон чисел, например {b}xspeed=(-10, 10){/b}, она выбирает число внутри этого диапазона, и все числа имеют равную вероятность выбора."

# game/particle_examples.rpy:341
translate russian test_particles_distribution_c0712523_1:

    # "The same goes for the starting position of a particle - all possible positions are equally likely to be chosen."
    "То же самое касается начальной позиции частицы — все возможные позиции имеют равную вероятность выбора."

# game/particle_examples.rpy:342
translate russian test_particles_distribution_163d4c3c_1:

    # "If you want to adjust the odds certain numbers are chosen, you can use a distribution function. This is a function that receives two numbers (the upper and lower range) and returns a number in that range."
    "Если вы хотите изменить вероятности выбора определённых чисел, можно использовать функцию распределения. Это функция, которая получает два числа (верхнюю и нижнюю границу диапазона) и возвращает число в этом диапазоне."

# game/particle_examples.rpy:343
translate russian test_particles_distribution_2aa5eec6_1:

    # "Three functions are built-in: \"linear\", the default, weights all options equally."
    "Три функции встроены: \"linear\", по умолчанию, одинаково взвешивает все варианты."

# game/particle_examples.rpy:346
translate russian test_particles_distribution_6278b613_1:

    # "If you set {b}distribution=\"gaussian\"{/b}, then the starting positions in the middle will be more likely than the ones at the edges."
    "Если вы зададите {b}distribution=\"gaussian\"{/b}, то начальные позиции в центре будут более вероятны, чем по краям."

# game/particle_examples.rpy:349
translate russian test_particles_distribution_bc828448_1:

    # "{b}distribution=\"arcsine\"{/b} is the opposite - the starting position is more likely to be at the extremes than in the middle."
    "{b}distribution=\"arcsine\"{/b} — противоположное — начальная позиция с большей вероятностью будет находиться на крайних значениях, чем в центре."

# game/particle_examples.rpy:352
translate russian test_particles_distribution_bc6938d4_1:

    # "Besides supplying {b}distribution{/b} for the particle starting position, you can also provide a distribution to any of the other parameters that take ranges, such as speed, acceleration, angle, or delay."
    "Помимо передачи {b}distribution{/b} для начальной позиции частицы, можно также передать распределение для любого другого параметра, принимающего диапазоны, например скорость, ускорение, угол или delay."

# game/particle_examples.rpy:353
translate russian test_particles_distribution_69b71e67_1:

    # "To do so, simply pass in the distribution function or name of an existing distribution function as the third argument, after your lower and upper range."
    "Для этого просто передайте функцию распределения или имя существующей функции распределения в качестве третьего аргумента, после нижней и верхней границы."

# game/particle_examples.rpy:354
translate russian test_particles_distribution_640ade4e_1:

    # "So, the animation showing now has {b}xspeed=(-200, 200, \"arcsine\"){/b}. That means speeds are more likely to be 200 or -200, and less likely to be 0."
    "Таким образом, демонстрируемая сейчас анимация имеет {b}xspeed=(-200, 200, \"arcsine\"){/b}. Это значит, что скорости 200 или -200 более вероятны, а 0 — менее вероятны."

# game/particle_examples.rpy:355
translate russian test_particles_distribution_f8f8d141_1:

    # "The parameters unique to FlutterParticles, like {b}flutter_xtime{/b} and {b}damp_yflutter{/b} all take parameters in this format also."
    "Параметры, уникальные для FlutterParticles, такие как {b}flutter_xtime{/b} и {b}damp_yflutter{/b}, также принимают параметры в этом формате."

# game/particle_examples.rpy:356
translate russian test_particles_distribution_19e0eca3_1:

    # "That's all for distribution functions."
    "Это всё о функциях распределения."

# game/particle_examples.rpy:363
translate russian test_particles_start_positions_bd6937db_1:

    # "By default, particles only start at the edges of the screen."
    "По умолчанию частицы появляются только на краях экрана."

# game/particle_examples.rpy:366
translate russian test_particles_start_positions_4e106cbf_1:

    # "However, you can also provide \"origin points\" to particles, to start them at specific locations."
    "Однако можно также передать частицам \"точки возникновения\", чтобы запускать их в определённых местах."

# game/particle_examples.rpy:369
translate russian test_particles_start_positions_7a6daa56_1:

    # "{b}origin_points{/b} can be a list of (xpos, ypos) positions where particles can start, or you can also provide a dictionary."
    "{b}origin_points{/b} может быть список позиций (xpos, ypos), в которых частицы могут появляться, или можно передать словарь."

# game/particle_examples.rpy:373
translate russian test_particles_start_positions_d4b6b718_1:

    # "The dictionary takes {b}x_min{/b}, {b}x_max{/b}, {b}y_min{/b} and {b}y_max{/b} values, which are valid ranges for the particle to start in."
    "Словарь принимает значения {b}x_min{/b}, {b}x_max{/b}, {b}y_min{/b} и {b}y_max{/b}, которые являются допустимыми пределами для появления частицы."

# game/particle_examples.rpy:375
translate russian test_particles_start_positions_506a58e8_1:

    # "In the current example, particles can spawn in this box here."
    "В текущем примере частицы могут появляться в этом прямоугольнике."

# game/particle_examples.rpy:380
translate russian test_particles_start_positions_45ba2afe_1:

    # "You can also provide a distribution function to the dictionary, or a function where you'll do the math yourself on where to place particles."
    "Можно также передать функции распределения в словарь, или функцию, в которой вы сами вычислите, где размещать частицы."

# game/particle_examples.rpy:383
translate russian test_particles_start_positions_38a255c7_1:

    # "The origin points dictionary can also be provided a {b}hotspots{/b} key, which takes a list of (x, y, width, height) tuples."
    "В словарь точек возникновения можно также передать ключ {b}hotspots{/b}, который принимает список кортежей (x, y, width, height)."

# game/particle_examples.rpy:389
translate russian test_particles_start_positions_3a2462cb_1:

    # "These hotspots act like miniature particle areas, though new particles will be distributed across the particle areas. The odds are higher for a larger hotspot to get a new particle."
    "Эти точки интереса действуют как миниатюрные области частиц, при этом новые частицы распределяются по областям частиц. Вероятность появления новой частицы в более крупной точке интереса выше."

# game/particle_examples.rpy:395
translate russian test_particles_start_positions_42d77481_1:

    # "Another property related to start positions is {b}position_variance{/b}."
    "Ещё одно свойство, связанное с начальными позициями, — {b}position_variance{/b}."

# game/particle_examples.rpy:396
translate russian test_particles_start_positions_64bb12e2_1:

    # "This is a good property to use for very high particle amounts, and fast speeds, when multiple particles may need to spawn on the same update cycle."
    "Это полезное свойство для очень большого количества частиц и быстрой скорости, когда несколько частиц могут появляться в одном цикле обновления."

# game/particle_examples.rpy:397
translate russian test_particles_start_positions_84a8abaa_1:

    # "{b}position_variance{/b} will slightly adjust the starting position of particles so they're not all starting exactly lined up at the edge of the particle area. It takes a number of seconds to \"rewind\" the animation to give it a slightly offset starting position."
    "{b}position_variance{/b} немного изменяет начальную позицию частиц, чтобы они не все начинали строго выстроенно на краю области частиц. Оно берёт число секунд для \"отката\" анимации, чтобы дать ей немного смещённую начальную позицию."

# game/particle_examples.rpy:398
translate russian test_particles_start_positions_62ab9e22_1:

    # "The rewind time is randomized between 0 and {b}position_variance{/b} seconds."
    "Время отката случайно выбирается в диапазоне от 0 до {b}position_variance{/b} секунд."

# game/particle_examples.rpy:402
translate russian test_particles_start_positions_73a167db_1:

    # "Occasionally, you may need to use {b}force_direction{/b} to determine which direction particles should primarily be falling from."
    "Иногда может понадобиться использовать {b}force_direction{/b}, чтобы определить, из какого направления частицы должны преимущественно падать."

# game/particle_examples.rpy:406
translate russian test_particles_start_positions_17ea0f2c_1:

    # "Generally, the animation will automatically determine the primary direction of particles based on their speeds. This influences which edge the particles spawn from when fast=False."
    "Обычно анимация автоматически определяет основное направление частиц на основе их скоростей. Это влияет на край, с которого частицы появляются при fast=False."

# game/particle_examples.rpy:407
translate russian test_particles_start_positions_2cfc12f1_1:

    # "However, if the particles are not coming from the direction you want, you can force it with {b}force_direction=\"vertical\"{/b} or {b}force_direction=\"horizontal\"{/b}."
    "Однако, если частицы идут не из нужного вам направления, можно заставить это с помощью {b}force_direction=\"vertical\"{/b} или {b}force_direction=\"horizontal\"{/b}."

# game/particle_examples.rpy:410
translate russian test_particles_start_positions_c0d8dc05_1:

    # "Finally, there's a property called {b}enter_exit_from_sides{/b}. This is useful if you're using multiple particle animations for layering an effect, and you don't want particles to spawn in or out from the sides of the animation."
    "Наконец, есть свойство {b}enter_exit_from_sides{/b}. Оно полезно, если вы используете несколько анимаций частиц для наслоения эффекта и не хотите, чтобы частицы появлялись или исчезали с боковой части анимации."

# game/particle_examples.rpy:411
translate russian test_particles_start_positions_470ce5ee_1:

    # "We'll remove the cropped sides of the backdrop to demonstrate. Here's the default setting, where particles can spawn in and out from the edges."
    "Мы уберём обрезанные стороны фона, чтобы продемонстрировать. Вот настройка по умолчанию, где частицы могут появляться и исчезать с краёв."

# game/particle_examples.rpy:415
translate russian test_particles_start_positions_23aa14d2_1:

    # "This version of the animation will not spawn or despawn from the sides. It always waits to clear the top/bottom edge (because this is a vertical animation - if it was horizontal, the opposite would be true). You can see this leaves a gap."
    "Эта версия анимации не появляется и не исчезает с боков. Она всегда ждёт очистки верхнего/нижнего края (поскольку это вертикальная анимация — если бы она была горизонтальной, было бы наоборот). Вы можете видеть, что это оставляет зазор."

# game/particle_examples.rpy:419
translate russian test_particles_start_positions_31a1268d_1:

    # "Normally you wouldn't want this setting, unless your particles are mostly falling straight down and you have this animation on-screen where the sides are visible (so it would be jarring to have a particle appear or disappear suddenly)."
    "Обычно этот параметр не нужен, если ваши частицы в основном падают строго вниз и эта анимация находится на экране, где видны стороны (так было бы резко, если бы частица внезапно появлялась или исчезала)."

# game/particle_examples.rpy:420
translate russian test_particles_start_positions_59ec49dd_1:

    # "That's all for this tutorial on starting positions."
    "Это всё для этого учебника по позициям возникновения."

# game/particle_examples.rpy:427
translate russian test_particles_masks_static_a32d4953_1:

    # "Sometimes you may want your particles to fade in or out at the edges instead of appearing from \"offscreen\" or in a particular spawn location."
    "Иногда вы можете хотеть, чтобы частицы появлялись или исчезали на краях вместо появления \"за экраном\" или в определённой точке возникновения."

# game/particle_examples.rpy:430
translate russian test_particles_masks_static_13b248f4_1:

    # "You can do so with {b}mask_borders{/b} and {b}circular_mask{/b}. This animation has {b}mask_borders=(0, 150){/b}, so the left/right borders are 0 and the top/right 150."
    "Можно сделать это с помощью {b}mask_borders{/b} и {b}circular_mask{/b}. У этой анимации {b}mask_borders=(0, 150){/b}, так что левый/правый край — 0, а верхний/нижний — 150."

# game/particle_examples.rpy:431
translate russian test_particles_masks_static_26c17a55_1:

    # "That means the top/bottom 150 pixels have a mask applied to make particles fade in and out."
    "Это значит, что верхние/нижние 150 пикселей имеют mask, применяемый для появления и исчезания частиц."

# game/particle_examples.rpy:434
translate russian test_particles_masks_static_be4c9981_1:

    # "With {b}circular_mask=True{/b} and {b}mask_borders=150{/b}, the mask becomes circular in shape."
    "С {b}circular_mask=True{/b} и {b}mask_borders=150{/b} mask становится круглой формы."

# game/particle_examples.rpy:436
translate russian test_particles_masks_static_1eb2a9c9_1:

    # "Another feature of these particles is that you can automatically create static images alongside the usual particle animation. You can use the configuration values at the top of this file to adjust the default behaviour."
    "Ещё одна особенность этих частиц — можно автоматически создавать статичные изображения вместе с обычной анимацией частиц. Можно использовать значения конфигурации в начале этого файла, чтобы настроить поведение по умолчанию."

# game/particle_examples.rpy:438
translate russian test_particles_masks_static_16ce9984_1:

    # "You can also override any of the defaults. For this animation, it will simply freeze when we turn on {b}test_particles_off{/b}. This is because it has the properties {b}create_static=True{/b} and {b}static_condition=\"test_particles_off\"{/b}."
    "Можно также переопределить любое из значений по умолчанию. Для этой анимации она просто замораживается, когда мы включаем {b}test_particles_off{/b}. Это потому, что у неё есть свойства {b}create_static=True{/b} и {b}static_condition=\"test_particles_off\"{/b}."

# game/particle_examples.rpy:439
translate russian test_particles_masks_static_78df6ade_1:

    # "You might notice, though, that this also froze all the rotating particles in the exact same position. We can fix this with {b}num_frames{/b} and {b}frame_time_range{/b}."
    "Однако вы можете заметить, что это также заморозило все вращающиеся частицы в абсолютно одинаковой позиции. Это можно исправить с помощью {b}num_frames{/b} и {b}frame_time_range{/b}."

# game/particle_examples.rpy:442
translate russian test_particles_masks_static_93a3b4c7_1:

    # "{b}num_frames{/b} is the number of distinct \"frames\" we want to capture in the static version. Lower numbers are easier on calculation, but it's static, so higher numbers shouldn't noticeably impact performance. We'll go with {b}num_frames=6{/b}."
    "{b}num_frames{/b} — это количество отдельных \"кадров\", которые мы хотим захватить в статической версии. Меньшие числа легче для вычислений, но это статичная картина, поэтому большие числа не должны заметно влиять на производительность. Мы возьмём {b}num_frames=6{/b}."

# game/particle_examples.rpy:443
translate russian test_particles_masks_static_04d6e7d5_1:

    # "{b}frame_time_range{/b} is the time period during which those frames are captured. If you have an actual frame-by-frame animation, this would be the total time it takes until the animation loops, e.g. (0.0, 0.6)."
    "{b}frame_time_range{/b} — это период времени, в котором эти кадры захватываются. Если у вас есть реальная поразрядная анимация, это было бы общее время до цикла анимации, например (0.0, 0.6)."

# game/particle_examples.rpy:444
translate russian test_particles_masks_static_8298dc55_1:

    # "Here, the animations tend to be around 3-6 seconds, so we'll go with {b}frame_time_range=(0.0, 3.0){/b}."
    "Здесь анимации обычно занимают около 3-6 секунд, поэтому мы возьмём {b}frame_time_range=(0.0, 3.0){/b}."

# game/particle_examples.rpy:445
translate russian test_particles_masks_static_f56765b2_1:

    # "You might want to set the lower range higher than 0 for some animations, such as animations which fade in and out, so you don't capture frames of the animation when it's invisible."
    "Для некоторых анимаций, например для тех, которые появляются и исчезают, стоит задать нижнюю границу выше 0, чтобы не захватывать кадры анимации, когда она невидима."

# game/particle_examples.rpy:447
translate russian test_particles_masks_static_d0a9cbac_1:

    # "If you want, you can also provide ImmersiveParticles with a specific image to use if the condition is fulfilled with {b}static_displayable{/b} e.g. {b}static_displayable=Null(){/b} or {b}static_displayable=\"static_petal_image\"{/b}"
    "Если хотите, можно также передать ImmersiveParticles конкретное изображение для использования при выполнении условия с помощью {b}static_displayable{/b}, например {b}static_displayable=Null(){/b} или {b}static_displayable=\"static_petal_image\"{/b}"

# game/particle_examples.rpy:451
translate russian test_particles_masks_static_1eae796c_1:

    # "This image will just show one giant petal if the static condition is True."
    "Это изображение просто покажет один гигантский лепесток, если статическое условие истинно."

# game/particle_examples.rpy:453
translate russian test_particles_masks_static_c2b7b91f_1:

    # "That's all for masks and static images!"
    "Это всё о mask и статичных изображениях!"

# game/particle_examples.rpy:460
translate russian test_flutter_particles_6bc96b72_1:

    # "This tool also comes with two new particle kinds, built off of the base ImmersiveParticles class. The first is FlutterParticles."
    "Этот инструмент также поставляется с двумя новыми видами частиц, построенными на основе базового класса ImmersiveParticles. Первым являются FlutterParticles."

# game/particle_examples.rpy:461
translate russian test_flutter_particles_429594ab_1:

    # "As you can see, they come with additional movement options that make particles flutter back and forth on a sine curve."
    "Как вы можете видеть, у них есть дополнительные опции движения, которые заставляют частицы колебаться взад-вперёд по синусоиде."

# game/particle_examples.rpy:465
translate russian test_flutter_particles_51c5f793_1:

    # "To define the flutter movement, there are several properties. First is {b}flutter_width{/b} and {b}flutter_height{/b}, which specify the width/height of the fluttering motion."
    "Чтобы определить движение колебания, есть несколько свойств. Первое — {b}flutter_width{/b} и {b}flutter_height{/b}, которые задают ширину/высоту колебательного движения."

# game/particle_examples.rpy:466
translate russian test_flutter_particles_0dfb833d_1:

    # "Here, it's represented by the red box. You can see all particles flutter back and forth within this area."
    "Здесь оно представлено красным прямоугольником. Вы можете видеть, как все частицы колышутся взад-вперёд в этой области."

# game/particle_examples.rpy:469
translate russian test_flutter_particles_1c16a5cf_1:

    # "You can adjust how fast it goes back and forth with {b}flutter_xtime{/b} and {b}flutter_ytime{/b}. Here it's set to {b}flutter_xtime=3.0{/b}, so it takes 3 seconds to go back and forth and return to the center."
    "Скорость взад-вперёд можно настроить с помощью {b}flutter_xtime{/b} и {b}flutter_ytime{/b}. Здесь задано {b}flutter_xtime=3.0{/b}, поэтому на движение взад-вперёд и возвращение в центр уходит 3 секунды."

# game/particle_examples.rpy:472
translate russian test_flutter_particles_3f4f515e_1:

    # "Smaller numbers, like 1.0, make it go back and forth much more quickly."
    "Меньшие числа, например 1.0, делают движение взад-вперёд намного быстрее."

# game/particle_examples.rpy:475
translate russian test_flutter_particles_4bfd690b_1:

    # "As with most movement properties, flutter_width/height and flutter_x/y_time all take a range of numbers, or a range of numbers + a distribution function."
    "Как и для большинства параметров движения, flutter_width/height и flutter_x/y_time принимают либо диапазон чисел, либо диапазон чисел + функцию распределения."

# game/particle_examples.rpy:479
translate russian test_flutter_particles_c9d4a2e1_1:

    # "There is also {b}damp_xflutter{/b} and {b}damp_yflutter{/b}, which can dampen fluttering motion over time, or un-dampen it. Positive numbers (0.0-1.0) mean the particle flutters less over time - 1.0 means zero fluttering at the end."
    "Есть также {b}damp_xflutter{/b} и {b}damp_yflutter{/b}, которые могут подавлять колебательное движение со временем или отключать это подавление. Положительные числа (0.0-1.0) означают, что частица колышется со временем всё меньше — 1.0 значит нулевое колебание в конце."

# game/particle_examples.rpy:483
translate russian test_flutter_particles_10a2b394_1:

    # "And negative numbers (-1.0-0.0) mean the particle starts off with less fluttering and flutters more as it falls. {b}damp_xflutter=-0.8{/b} seen here means the particle flutters only 20%% of its usual amount at the start."
    "А отрицательные числа (-1.0-0.0) означают, что частица начинает с меньшим колебанием и колышется больше по мере падения. {b}damp_xflutter=-0.8{/b}, как видно здесь, значит, что частица на старте колышется только 20%% от обычного объёма."

# game/particle_examples.rpy:487
translate russian test_flutter_particles_ef8c9d4e_1:

    # "The flutter xtime and ytime also have acceleration and deceleration via {b}flutter_xacceleration{/b} and {b}flutter_yacceleration{/b}. Positive numbers increase the time it takes to complete a flutter cycle."
    "Колебание xtime и ytime также имеет ускорение и замедление через {b}flutter_xacceleration{/b} и {b}flutter_yacceleration{/b}. Положительные числа увеличивают время, необходимое для завершения цикла колебания."

# game/particle_examples.rpy:490
translate russian test_flutter_particles_2a2764cc_1:

    # "On the other hand, negative numbers will decrease the time it takes to complete a flutter cycle, which has the effect of \"speeding up\" the fluttering motion over time."
    "С другой стороны, отрицательные числа уменьшают время, необходимое для завершения цикла колебания, что эффективно \"ускоряет\" колебание со временем."

# game/particle_examples.rpy:496
translate russian test_flutter_particles_6037b1fb_1:

    # "Flutter particles also have a special property \"start_anywhere\", which will let particles spawn in anywhere on the screen."
    "Частицы колебания также имеют особое свойство \"start_anywhere\", которое позволяет частицам появляться где угодно на экране."

# game/particle_examples.rpy:497
translate russian test_flutter_particles_20e2c4e6_1:

    # "If you use this property, may also want to provide a {b}lifetime{/b} so the particles can be replaced when the lifetime is up."
    "Если вы используете это свойство, возможно, также стоит задать {b}lifetime{/b}, чтобы частицы могли заменяться при истечении времени жизни."

# game/particle_examples.rpy:498
translate russian test_flutter_particles_dea2fdbf_1:

    # "This is great for effects that fade in and out, such as fireflies."
    "Это отлично подходит для эффектов, которые появляются и исчезают, например для светлячков."

# game/particle_examples.rpy:499
translate russian test_flutter_particles_a5276c8a_1:

    # "And that's all for flutter particles!"
    "Это всё о частицах колебания!"

# game/particle_examples.rpy:507
translate russian test_perspective_particles_2be729bf_1:

    # "The third particle animation variant is called PerspectiveParticles. It creates particles in \"stages\", so they look like they get farther away the higher the ypos."
    "Третий вариант анимации частиц называется PerspectiveParticles. Он создаёт частицы \"ступенями\", так что они выглядят отдаляющимися по мере роста ypos."

# game/particle_examples.rpy:510
translate russian test_perspective_particles_5e01a278_1:

    # "For example, this animation has {b}stages=2{/b}. The min_scale is set to 0.25, and the max_scale to 0.75, so the particles appear at 25%% size on the top half, and 75%% size on the bottom half."
    "Например, у этой анимации {b}stages=2{/b}. min_scale задан как 0.25, а max_scale — 0.75, так что частицы появляются размером 25%% в верхней половине и 75%% в нижней половине."

# game/particle_examples.rpy:512
translate russian test_perspective_particles_7ac17b21_1:

    # "For perspective particles, you need to provide a {b}lifetime{/b} for how long the particle should be on screen before it disappears. This animation has 6 frames at 0.04s apiece, so its lifetime is 0.04*6=0.24"
    "Для перспективных частиц нужно задать {b}lifetime{/b} — как долго частица должна быть на экране до исчезновения. У этой анимации 6 кадров по 0.04 секунды, поэтому её lifetime равен 0.04*6=0.24."

# game/particle_examples.rpy:515
translate russian test_perspective_particles_0a7db37b_1:

    # "You may also want to set {b}distribute_fast_start{/b} to 0.24 (the length of the animation) to ensure that particles do not all begin on the same animation frame, as seen here."
    "Можно также задать {b}distribute_fast_start{/b} равным 0.24 (длине анимации), чтобы частицы не начинали все с одного кадра анимации, как видно здесь."

# game/particle_examples.rpy:519
translate russian test_perspective_particles_c986653f_1:

    # "You should also set num_frames if you're going to use static versions of these particles, to make sure the particles do not freeze on the same frame. Here, {b}num_frames=6{/b}."
    "Если вы будете использовать статичные версии этих частиц, также стоит задать num_frames, чтобы частицы не застыли на одном кадре. Здесь {b}num_frames=6{/b}."

# game/particle_examples.rpy:521
translate russian test_perspective_particles_502b8af1_1:

    # "You don't have to provide {b}frame_time_range{/b} if the particle's lifetime or distribute_fast_start number can be used instead. Otherwise, it works as described earlier."
    "Не обязательно задавать {b}frame_time_range{/b}, если можно использовать lifetime или distribute_fast_start частицы. В противном случае он работает, как описано ранее."

# game/particle_examples.rpy:524
translate russian test_perspective_particles_007b2a48_1:

    # "Perspective particles can also be provided {b}origin_points{/b} as described earlier."
    "Перспективным частицам также можно передать {b}origin_points{/b}, как описано ранее."

# game/particle_examples.rpy:530
translate russian test_perspective_particles_cc01bb59_1:

    # "Though, you may find the {b}hotspots{/b} key for an {b}origin_points{/b} dictionary the most helpful. The height of the particle area for size distribution will be automatically calculated based on the hotspot areas."
    "Однако ключ {b}hotspots{/b} для словаря {b}origin_points{/b} может оказаться наиболее полезным. Высота области частиц для распределения размера будет автоматически рассчитываться на основе областей точек интереса."

# game/particle_examples.rpy:537
translate russian test_perspective_particles_8ea70dc5_1:

    # "This means you can use the image location picker to select areas where your particles will spawn, which will allow you to avoid obstacles like trees or fences in your foreground without cutting them out in an image editor."
    "Это значит, что можно использовать выбор location изображения, чтобы выбрать области, где будут появляться частицы, что позволит избежать препятствий, вроде деревьев или заборов на переднем плане, не вырезая их в редакторе изображений."

# game/particle_examples.rpy:538
translate russian test_perspective_particles_0b2037b0_1:

    # "And that's all for perspective particles! They're best used with animations like the rain splashes to add some depth to your background animations."
    "Это всё о перспективных частицах! Они лучше всего подходят для анимаций вроде всплесков дождя, чтобы добавить глубину вашим фоновым анимациям."

# game/particle_examples.rpy:598
translate russian test_particles_snow_967ea8db_1:

    # "Here is a snow example. It's made up of multiple layers that we'll look at one by one."
    "Вот пример снегопада. Он состоит из нескольких слоёв, которые мы посмотрим по порядку."

# game/particle_examples.rpy:599
translate russian test_particles_snow_d11710b9_1:

    # "Adding some flutter_width will help the snow movement look more natural."
    "Добавление flutter_width поможет движению снега выглядеть более естественно."

# game/particle_examples.rpy:603
translate russian test_particles_snow_801b76f5_1:

    # "First, the background layer. This should be made up of the smallest particles, falling at the slowest speeds."
    "Сначала — задний слой. Он должен состоять из самых мелких частиц, падающих с наименьшей скоростью."

# game/particle_examples.rpy:604
translate russian test_particles_snow_39d04821_1:

    # "It's also good if you use the masking tools or foreground elements to prevent the snow from falling all the way to the bottom of the screen."
    "Также хорошо, если вы используете инструменты маскирования или элементы переднего плана, чтобы не дать снегу падать прямо до нижнего края экрана."

# game/particle_examples.rpy:605
translate russian test_particles_snow_dc06ab24_1:

    # "This is to give the impression that it's positioned farther back, and hitting the ground off in the distance."
    "Это создаёт впечатление, что он расположен дальше назад и падает на землю вдалеке."

# game/particle_examples.rpy:608
translate russian test_particles_snow_8d67a8a7_1:

    # "Next is the midground layer. These particles fall a bit faster, and disappear a bit later than the background particles."
    "Далее — слой среднего плана. Эти частицы падают немного быстрее и исчезают немного позже частиц заднего плана."

# game/particle_examples.rpy:611
translate russian test_particles_snow_72dfe34f_1:

    # "Next is a second midground layer, with the fastest particles yet."
    "Далее — второй слой среднего плана, с самыми быстрыми частицами."

# game/particle_examples.rpy:614
translate russian test_particles_snow_f9b7b856_1:

    # "And finally, the foreground. This layer only has a few particles, with start times on a delay."
    "И, наконец, передний план. В этом слое всего несколько частиц, со временем старта с задержкой."

# game/particle_examples.rpy:615
translate russian test_particles_snow_95ec653c_1:

    # "Its particles are the biggest and closest to the camera, and they have some ATL applied to them for added interest."
    "Его частицы — самые большие и ближайшие к камере, и на них применены некоторые ATL для дополнительного интереса."

# game/particle_examples.rpy:681
translate russian test_particles_campfire_c4e28171_1:

    # "Here we have a mock campfire."
    "Здесь у нас макет костра."

# game/particle_examples.rpy:685
translate russian test_particles_campfire_c2ec88af_1:

    # "It uses three different effects. First, there's the smoke. It's actually made up of the snow particles! Just really, really transparent."
    "Он использует три разных эффекта. Сначала дым. Он, на самом деле, состоит из частиц снега! Только очень-очень прозрачный."

# game/particle_examples.rpy:690
translate russian test_particles_campfire_304eb3dc_1:

    # "If we turn up the opacity, you can see what's happening a bit more clearly."
    "Если мы увеличим непрозрачность, вы сможете немного яснее видеть, что происходит."

# game/particle_examples.rpy:691
translate russian test_particles_campfire_c436cb14_1:

    # "There are 500 particles, in fact. Because they're so transparent, when they stack up, they create interesting shapes."
    "Фактически, здесь 500 частиц. Поскольку они очень прозрачные, когда они накладываются, они создают интересные формы."

# game/particle_examples.rpy:695
translate russian test_particles_campfire_0abc0efe_1:

    # "In particular, these particles have a very low yacceleration so that they slow down as they rise. They also have three origin points behind the campfire image."
    "В частности, у этих частиц очень низкое yacceleration, поэтому они замедляются по мере подъёма. У них также есть три точки возникновения за образом костра."

# game/particle_examples.rpy:698
translate russian test_particles_campfire_41fea14f_1:

    # "Next are the sparks. These are fast moving flutter particles that come in shades of yellow and orange - recoloured from the included dust particles."
    "Далее — искры. Это быстро движущиеся колебательные частицы, которые бывают оттенков жёлтого и оранжевого — перекрашенные из входящих частиц пыли."

# game/particle_examples.rpy:699
translate russian test_particles_campfire_455ed10f_1:

    # "It has a single origin point behind the campfire and includes some fluttering motion that's undampened over time. They have positive yacceleration to move faster over time."
    "У них одна точка возникновения за костром и включено колебательное движение, которое не подавляется со временем. У них положительное yacceleration, чтобы со временем двигаться быстрее."

# game/particle_examples.rpy:702
translate russian test_particles_campfire_d2671b50_1:

    # "Finally, the glowing campfire uses matrixcolor to tint the colour between reds and yellows in a flickering cycle."
    "Наконец, светящийся костёр использует matrixcolor, чтобы подкрашивать цвет между оттенками красного и жёлтого в мерцающем цикле."

# game/particle_examples.rpy:703
translate russian test_particles_campfire_9650153b_1:

    # "You can make a mask of your fire asset to achieve this effect and put the particles behind the flames."
    "Можно сделать mask вашего огненного ресурса, чтобы получить этот эффект, и разместить частицы позади костров."

# game/particle_examples.rpy:820
translate russian test_particles_leaves_e64d5060_1:

    # "Leaves benefit greatly from fluttering motion. I also suggest adding some rotation and or x/yzoom adjustments to the largest leaf images."
    "Листья сильно выигрывают от колебательного движения. Я также предлагаю добавить некоторые настройки поворота и/или x/yzoom к самым большим изображениям листьев."

# game/particle_examples.rpy:821
translate russian test_particles_leaves_9243c080_1:

    # "What will also elevate this effect is layering, particularly if you're able to mask out your trees to put the farthest back leaves behind some of them."
    "Что также вызовет этот эффект — это наслоение, особенно если вы сможете вырезать ваши деревья, чтобы разместить самые задние листья за некоторыми из них."

# game/particle_examples.rpy:827
translate russian test_particles_leaves_61395534_1:

    # "This backmost layer has the most leaves, falling the slowest. They disappear earlier, at the 'horizon line.'"
    "У самого заднего слоя больше всего листьев, падающих медленнее всего. Они исчезают раньше, на \"линии горизонта\"."

# game/particle_examples.rpy:834
translate russian test_particles_leaves_f59ce04b_1:

    # "These two middle layers have more leaves, falling faster."
    "Эти два слоя среднего плана имеют больше листьев, падающих быстрее."

# game/particle_examples.rpy:839
translate russian test_particles_leaves_77279d6c_1:

    # "And finally, the full-screen leaves cover the whole screen height."
    "А, наконец, листья на весь экран покрывают всю высоту экрана."

# game/particle_examples.rpy:901
translate russian test_particles_fireflies_23e9f23e_1:

    # "The key to these fireflies is in the layering."
    "Ключ к этим светлячкам — в наслоении."

# game/particle_examples.rpy:904
translate russian test_particles_fireflies_f9476bd8_1:

    # "Layer 1 has the smallest particles, moving the slowest, and with the highest number."
    "Слой 1 имеет самые мелкие частицы, двигающиеся медленнее всего и в наибольшем количестве."

# game/particle_examples.rpy:906
translate russian test_particles_fireflies_86bac612_1:

    # "Layer 2 has bigger particles, moving a bit faster, and with a lower number."
    "Слой 2 имеет более крупные частицы, двигающиеся немного быстрее и в меньшем количестве."

# game/particle_examples.rpy:908
translate russian test_particles_fireflies_1e82fe33_1:

    # "Layer 3 has only 2 particles, added on a delay, with the most movement."
    "Слой 3 имеет всего 2 частицы, добавленные с задержкой, с наибольшим движением."

# game/particle_examples.rpy:917
translate russian test_particles_fireflies_eda29661_1:

    # "Depending on your background, you can adjust the xysize of these animations also so the fireflies appear to only be at a certain height."
    "В зависимости от вашего фона, можно также настроить xysize этих анимаций, чтобы светлячки появлялись только на определённой высоте."

# game/particle_examples.rpy:958
translate russian test_particles_rain_82d59be0_1:

    # "For rain, it really helps if you can add rain splashes around your background."
    "Для дождя очень помогает, если вы можете добавить всплески дождя вокруг вашего фона."

# game/particle_examples.rpy:959
translate russian test_particles_rain_f8606091_1:

    # "Often this means mapping out rectangles where you can put the particles, or making a mask to apply to the particles so they only appear in certain areas."
    "Часто это означает разметку прямоугольников, где можно разместить частицы, или создание mask для применения к частицам, чтобы они появлялись только в определённых областях."

# game/particle_examples.rpy:960
translate russian test_particles_rain_163b918b_1:

    # "If you use AlphaMask, be sure to set the xysize of the splash animation to the xysize of the mask image."
    "Если вы используете AlphaMask, обязательно задайте xysize анимации всплеска равным xysize mask-изображения."

# game/particle_examples.rpy:964
translate russian test_particles_rain_69ffa3b5_1:

    # "Try different splash animations for different surfaces also. Some look better on wet surfaces, and others on dry or uneven surfaces."
    "Попробуйте разные анимации всплесков для разных поверхностей. Некоторые лучше смотрятся на влажных поверхностях, другие — на сухих или неровных."

# game/particle_examples.rpy:967
translate russian test_particles_rain_5b4fce1e_1:

    # "As per usual, layering is also helpful."
    "Как обычно, наслоение также полезно."

# game/particle_examples.rpy:970
translate russian test_particles_rain_a4d4d264_1:

    # "In particular, if you want heavier rain, don't just speed up the particles, but also increase the yzoom of your particle image. Otherwise, your particles will look like dotted lines."
    "В частности, если хотите более сильный дождь, не просто ускоряйте частицы, но также увеличивайте yzoom вашего изображения частиц. Иначе ваши частицы будут выглядеть как пунктирные линии."

# game/particle_examples.rpy:973
translate russian test_particles_rain_b939dcee_1:

    # "If you make the particle longer instead, it looks like it's motion blurred from how fast it's falling."
    "Если вместо этого сделать частицу длиннее, получится эффект, будто она расплывается от скорости падения."

translate russian strings:

    # game/particle_examples.rpy:66
    old "Walkthroughs"
    new "Обзоры"

    # game/particle_examples.rpy:69
    old "Image, amount, and particle_size"
    new "Изображение, количество и particle_size"

    # game/particle_examples.rpy:72
    old "Speed, velocity, and acceleration"
    new "Скорость, вектор скорости и ускорение"

    # game/particle_examples.rpy:75
    old "Slow start, fast, and delay"
    new "Замедленный старт, fast и delay"

    # game/particle_examples.rpy:78
    old "Distribution functions"
    new "Функции распределения"

    # game/particle_examples.rpy:81
    old "Start positions"
    new "Начальные позиции"

    # game/particle_examples.rpy:84
    old "Masks and static images"
    new "Mask и статичные изображения"

    # game/particle_examples.rpy:87
    old "Flutter Particles"
    new "Частицы колебания"

    # game/particle_examples.rpy:90
    old "Perspective Particles"
    new "Перспективные частицы"

    # game/particle_examples.rpy:93
    old "-> Particle Examples"
    new "-> Примеры частиц"

    # game/particle_examples.rpy:100
    old "Falling snow"
    new "Падающий снег"

    # game/particle_examples.rpy:102
    old "Campfire smoke and sparks"
    new "Дым и искры костра"

    # game/particle_examples.rpy:104
    old "Falling leaves"
    new "Падающие листья"

    # game/particle_examples.rpy:106
    old "Fireflies"
    new "Светлячки"

    # game/particle_examples.rpy:108
    old "Rain"
    new "Дождь"

    # game/particle_examples.rpy:110
    old "-> Back to walkthroughs"
    new "-> Назад к обзорам"

