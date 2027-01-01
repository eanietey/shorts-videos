L=[('hook',"Why does your stomach growl?",.35,1.08),
('quiet',"The room goes silent. And your belly picks that moment to speak.",.35,1.06),
('wrong',"You think it's shouting, feed me. But a full belly can growl too.",.35,1.06),
('tube',"Here's why. Your gut is a long, hollow tube, with liquid and gas inside.",.3,1.06),
('squeeze',"Its walls keep squeezing. So it all gurgles along, like water in old pipes.",.35,1.06),
('where',"And it isn't always your stomach. Just as often, it's your small intestine.",.35,1.07),
('loud',"So why is it louder when you're empty? There's nothing in there to muffle it.",.35,1.07),
('sweep',"And that's when the cleaning starts. A wave of squeezes sweeps the leftovers along.",.35,1.07),
('again',"Between meals, it can return every hour or two. Scientists call it the housekeeper.",.35,1.07),
('brain',"Does that wave also tell your brain you're hungry? Newer research says, maybe.",.35,1.07),
('name',"The noise even has a name. Borborygmi. Ancient Greek, for rumbling.",.35,1.05),
('safe',"Most belly sounds are normal. But if you also feel sick, and it won't pass, ask a doctor.",.4,1.07),
('last',"So when the room goes quiet, relax. It may just be the cleaning crew.",.4,1.06),
('end',"Stay curious. There's always more to know.",.3,1),
('follow',"Follow for more.",1.9,1)]
# the voice needs this spelling to say it right (bor-buh-RIG-my); the caption keeps the real word
L=[(a,b.replace('Borborygmi','Borber rigmye'),c,d) for a,b,c,d in L]
