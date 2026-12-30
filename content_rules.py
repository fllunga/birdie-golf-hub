PAGES = []
def page(**k): PAGES.append(k)

page(id=1, sec="rules", slug="golf-terms", type="article",
 title="Golf terms explained: the beginner's glossary",
 desc="Every golf term a beginner hears on day one, from par and birdie to fore, gimme and slope rating, explained in plain English.",
 photo="Photo: scorecard, pencil and ball on a green",
 answer="Golf has its own language, but you only need about 40 words to follow a round. The most important is **par**, the number of strokes a good player should take on a hole. Almost every scoring term is measured against it.",
 body="""
## Scoring terms

| Term | Score on the hole | On a par 4 |
| --- | --- | --- |
| Albatross (double eagle) | 3 under par | 1 |
| Eagle | 2 under par | 2 |
| Birdie | 1 under par | 3 |
| Par | Level with par | 4 |
| Bogey | 1 over par | 5 |
| Double bogey | 2 over par | 6 |
| Triple bogey | 3 over par | 7 |

A **hole-in-one** (or **ace**) is holing your tee shot. On a par 3 that is also an eagle, and on a par 4 it is an albatross.

## The course

- **Tee box**: where each hole starts. Most courses have several sets of tees at different lengths. Beginners should play the forward tees.
- **Fairway**: the short-mown grass between tee and green, where you want your ball.
- **Rough**: longer grass either side of the fairway.
- **Green**: the very short grass around the hole, where you putt.
- **Fringe** or **apron**: the slightly longer collar around the green.
- **Bunker**: a sand hazard. Many golfers call it a sand trap.
- **Penalty area**: water or other areas marked with red or yellow stakes.
- **Out of bounds (OB)**: beyond the white stakes. A ball here costs you a penalty stroke and a replay from where you hit.
- **Pin** or **flagstick**: the flag that marks the hole.

## Shots and swing words

- **Drive**: a full shot from the tee, usually with a driver.
- **Approach**: a shot aimed at the green.
- **Chip**: a short, low shot onto the green from just off it.
- **Pitch**: a higher, softer short shot.
- **Putt**: a rolling stroke on the green.
- **Slice**: for a right-hander, a shot that curves sharply right. Here's [how to fix a slice](../../how-to/how-to-fix-a-slice/index.html).
- **Hook**: the opposite, curving sharply left.
- **Fade** and **draw**: gentle, controlled versions of a slice and a hook.
- **Divot**: the piece of turf your club takes. Replace it or fill it with sand.
- **Fat** and **thin**: hitting the ground before the ball (fat) or catching the ball too high on the clubface (thin).

To measure these numbers yourself, a [launch monitor](../../gear/best-budget-launch-monitors/index.html) records swing speed, launch and spin on every shot.

## Etiquette and slang

- **Fore!**: shouted to warn anyone your ball might hit. Shout it early and loudly.
- **Gimme**: a short putt your playing partners agree you don't need to hole. Common in casual rounds, not allowed in official stroke play.
- **Mulligan**: an unofficial do-over shot in a casual round.
- **Honors**: the right to tee off first, usually earned by the lowest score on the previous hole.
- **Ready golf**: playing when you're ready rather than strictly in turn, to keep pace.
- **Pin high**: a ball level with the hole, though to one side.
- **Up and down**: getting the ball in the hole in two shots from off the green.

Good etiquette is also about [pace of play](../../how-to/how-long-does-golf-take/index.html) and following the [dress code](../../how-to/what-to-wear-golfing/index.html).

## Handicap words

- **Handicap Index**: a number showing your playing ability. [Full guide to golf handicaps](../golf-handicap/index.html).
- **Scratch golfer**: someone with a handicap of zero. Here's what it takes to become a [scratch golfer](../scratch-golfer/index.html).
- **Course Rating** and **Slope Rating**: how hard a course is for a scratch golfer, and how much harder it plays for everyone else.

A [scratch golfer](../scratch-golfer/index.html) plays to a handicap of zero; see [what a good golf score is](../good-golf-score/index.html) for the rest of us.

## Game formats

- **Stroke play**: count every shot. Lowest total wins.
- **Match play**: win individual holes. Most holes won takes the match.
- **Scramble**: a team format where everyone plays from the best shot. [Scramble rules](../golf-scramble/index.html).
- **Skins**: each hole is worth a prize. Ties carry the prize to the next hole.

## Put the words to use

Once the jargon makes sense, scoring gets more fun: our guides to [what a birdie is](../what-is-a-birdie/index.html) and [what a bogey is](../what-is-a-bogey/index.html) show how each one happens on real holes.

If you're still building a bag, start with the [best golf clubs for beginners](../../gear/best-golf-clubs-for-beginners/index.html) and check [how many clubs are in a golf bag](../../how-to/how-many-clubs-in-a-golf-bag/index.html) before you buy extras.

The four [golf majors](../golf-majors/index.html) are where you'll hear most of these terms on TV.
""",
 faqs=[("What does par mean in golf?","Par is the number of strokes an expert golfer is expected to need on a hole or a whole course, usually 3, 4 or 5 per hole and 70 to 72 for 18 holes."),
       ("What does fore mean in golf?","Fore is a warning shout that your ball is heading towards someone. If you hear it, cover your head and turn away."),
       ("What is a gimme in golf?","A gimme is a short putt your playing partners let you count as holed without hitting it. It's a casual-round courtesy, not part of the official rules.")],
 related=[5,6,4,11])

page(id=4, sec="rules", slug="golf-handicap", type="article",
 title="What is a golf handicap and how do you calculate it?",
 desc="A golf handicap levels the playing field between golfers of different abilities. Here's how the World Handicap System works and how to get yours.",
 photo="Photo: player entering a score on a phone app beside a scorecard",
 answer="A golf handicap is a number that measures your playing ability, so golfers of different skill levels can compete fairly. Under the World Handicap System, your **Handicap Index** is the average of your best 8 score differentials from your most recent 20 rounds. The lower the number, the better the golfer.",
 body="""
## How a handicap works in a match

If you have a handicap of 20 and your friend has 10, you receive roughly 10 more strokes over 18 holes. Your **net score** (gross score minus handicap strokes) is what you compare. That's why a beginner can genuinely beat a better player on handicap.

## The three numbers you'll see

| Number | What it is |
| --- | --- |
| Handicap Index | Your portable ability rating, e.g. 18.4. Maximum 54.0 |
| Course Handicap | How many strokes you get on a specific course from specific tees |
| Playing Handicap | Your Course Handicap adjusted for the format (e.g. a scramble or four-ball) |

## How to calculate a score differential

Each round you post becomes a **score differential**:

> Score differential = (113 ÷ Slope Rating) × (Adjusted Gross Score − Course Rating − Playing Conditions Calculation)

**Example:** you shoot 98 on a course with a Course Rating of 71.2 and a Slope Rating of 125. Ignoring any playing conditions adjustment: (113 ÷ 125) × (98 − 71.2) = 0.904 × 26.8 = **24.2**.

Your Handicap Index is the average of your 8 lowest differentials from your last 20 rounds.

## What's an "adjusted gross score"?

Before posting, bad holes are capped. The maximum you post on any hole is **net double bogey**: double bogey plus any handicap strokes you receive on that hole. One disaster hole won't wreck your handicap.

## How to get an official handicap

1. Join a golf club or an authorized handicap provider in your country (in the US that's usually through a club linked to the USGA's system).
2. Play and post scores. You need **54 holes** in total to get your first Handicap Index. They can be any mix of 9 and 18-hole rounds.
3. Keep posting every acceptable round. Your index updates daily as new scores come in.

Your handicap will drop as you play more; a [scratch golfer](../scratch-golfer/index.html) is someone whose handicap has reached zero, and an [albatross](../what-is-an-albatross/index.html) is one of the rarest scores at any level.

## What is a good handicap?

There's no single answer, but as a rough guide:

For score targets without a handicap, see [what a good golf score is](../good-golf-score/index.html). A [scramble](../golf-scramble/index.html) often uses handicaps to balance teams.

| Handicap Index | What it usually means |
| --- | --- |
| 36+ | New golfer, still learning contact and course management |
| 20–35 | Regular recreational golfer, typically shooting 90s to 100s |
| 10–19 | Solid club golfer, often shooting 80s |
| 1–9 | Low handicapper, regularly in the 70s |
| 0 or plus | [Scratch golfer](../scratch-golfer/index.html) or better |

Most recreational golfers sit somewhere in the mid-teens to the 20s. If you're new, don't worry about the number. Just post your scores and watch it fall.

## Course Handicap formula

> Course Handicap = Handicap Index × (Slope Rating ÷ 113) + (Course Rating − Par)

The Slope Rating tells you how much harder the course plays for a bogey golfer than for a scratch golfer. 113 is the average.

## Lowering your handicap

Most handicap drops come from practice, not new gear.

A [golf net](../../gear/best-golf-nets/index.html) at home lets you groove your swing between rounds, a [home golf simulator](../../gear/best-golf-simulator-for-home/index.html) keeps you playing through winter, and one of the [best budget launch monitors](../../gear/best-budget-launch-monitors/index.html) shows whether your swing changes are working.

If your scores are creeping up with age, the [best golf clubs for seniors](../../gear/best-golf-clubs-for-seniors/index.html) and low-compression [golf balls for seniors](../../gear/best-golf-balls-for-seniors/index.html) can win back distance.
""",
 faqs=[("How many rounds do you need for a golf handicap?","You need scores from 54 holes in total, made up of any combination of 9 and 18-hole rounds, to get your first Handicap Index."),
       ("What is the maximum golf handicap?","Under the World Handicap System the maximum Handicap Index is 54.0."),
       ("What is the average golf handicap?","Most recreational golfers have a handicap somewhere between the mid-teens and the mid-20s. Men's averages tend to be lower than women's.")],
 related=[10,19,1,6])

page(id=5, sec="rules", slug="what-is-a-birdie", type="article",
 title="What is a birdie in golf?",
 desc="A birdie is one stroke under par on a hole. See what that means on par 3s, 4s and 5s, where the name came from, and how beginners can make one.",
 photo="Photo: ball on the lip of the cup, low angle",
 answer="A **birdie** is a score of one stroke under par on a single hole. On a par 4, that means getting the ball in the hole in 3 strokes.",
 body="""
## Birdie scores on each type of hole

| Hole | Par | Birdie score |
| --- | --- | --- |
| Short hole | Par 3 | 2 |
| Medium hole | Par 4 | 3 |
| Long hole | Par 5 | 4 |

## Where the name comes from

The most-told story dates to 1899 at Atlantic City Country Club in New Jersey. A player hit a great shot and his partner called it "a bird of a shot". "Bird" was American slang for something excellent at the time. The name stuck, and later scores borrowed the bird theme: [eagle](../what-is-an-eagle/index.html) for two under par and [albatross](../what-is-an-albatross/index.html) for three under.

## How often do beginners make birdies?

Not often, and that's fine. For a golfer shooting around 100, a birdie might come once every few rounds. Your first one is a milestone worth remembering. Professionals average roughly three to four birdies per round.

## The easiest way to make your first birdie

1. **Target the par 5s.** You have an extra shot. Three decent shots and two putts is a par, and one good putt turns it into a birdie.
2. **Play the forward tees.** Shorter holes mean shorter approach shots.
3. **Work on your putting.** Most birdies for amateurs come from holing one putt from 10 to 20 feet. Ten minutes of putting practice before a round helps.
4. **Short par 3s.** Hit the green, hole the putt.

## Related scoring terms

- One over par: [bogey](../what-is-a-bogey/index.html)
- Level: [par](../what-is-par/index.html)
- Two under: [eagle](../what-is-an-eagle/index.html)
- Three under: [albatross](../what-is-an-albatross/index.html)

For every other word you'll hear on the course, see our full list of [golf terms](../golf-terms/index.html).

See the whole list on our [golf terms glossary](../golf-terms/index.html).

## Making more birdies

Birdies usually start with a good drive and a solid approach.

Our [best driver for beginners](../../gear/best-driver-for-beginners/index.html) picks help with the first part, and a [budget launch monitor](../../gear/best-budget-launch-monitors/index.html) shows your real carry distances so you choose the right club for the second.

Many new golfers make their first birdie in a [golf scramble](../golf-scramble/index.html), where the team plays the best shot each time. Two under par is an [eagle in golf](../what-is-an-eagle/index.html), and it's far rarer.
""",
 owner="Add your own first-birdie story here, and a photo of the scorecard if you have it.",
 faqs=[("What is a birdie on a par 5?","A birdie on a par 5 is a score of 4."),
       ("What is a double birdie?","Golfers sometimes jokingly call two under par a double birdie, but the correct term is an eagle."),
       ("Is a birdie good in golf?","Yes. A birdie is one better than par, so it's an excellent score on any hole, especially for beginners.")],
 related=[8,6,7,9])

page(id=6, sec="rules", slug="what-is-par", type="article",
 title="What is par in golf?",
 desc="Par is the score an expert golfer is expected to make on a hole or course. Here's how par is set, what over and under par mean, and what par is for beginners.",
 photo="Photo: tee sign showing hole number, par and yardage",
 answer="**Par** is the number of strokes an expert golfer is expected to need to finish a hole or a whole course. Holes are usually par 3, 4 or 5, and most 18-hole courses add up to a par of 70 to 72.",
 body="""
## How par is set

Par is based mostly on a hole's length, with an allowance of **two putts** on every green. A par 4 assumes two shots to reach the green and two putts.

Because women's tees are shorter, clubs built for women are lighter and more lofted too; see the [best golf clubs for women](../../gear/best-golf-clubs-for-women/index.html).

| Par | Expert plan | Rough men's length |
| --- | --- | --- |
| Par 3 | 1 shot to the green + 2 putts | Up to about 260 yards |
| Par 4 | 2 shots to the green + 2 putts | About 240 to 490 yards |
| Par 5 | 3 shots to the green + 2 putts | About 450 to 710 yards |

Lengths are rough guides. Slope, elevation and hazards also play a part, and women's tees are shorter.

## What "over par" and "under par" mean

Scores are often described against par rather than as a total:

Tour players at [the majors](../golf-majors/index.html) regularly finish well under par; a [scratch golfer](../scratch-golfer/index.html) averages around par on a typical course.

- **Even par (E)**: level with par.
- **Under par**: fewer strokes than par, shown with a minus sign. 3-under is written −3.
- **Over par**: more strokes than par, shown with a plus sign. +5 means five over.

On a par-72 course, a score of 85 is +13 (13 over par).

## Every score relative to par

| Score vs par | Name |
| --- | --- |
| −3 | [Albatross](../what-is-an-albatross/index.html) |
| −2 | [Eagle](../what-is-an-eagle/index.html) |
| −1 | [Birdie](../what-is-a-birdie/index.html) |
| 0 | Par |
| +1 | [Bogey](../what-is-a-bogey/index.html) |
| +2 | Double bogey |
| +3 | Triple bogey |

## What should par mean to a beginner?

Par is the expert's target, not yours. A much better personal target is **bogey golf**: one over par per hole. On a par-72 course that's a score of 90, which most recreational golfers would be very happy with. If you're brand new, aim for double bogey (108) and treat every par as a win.

For realistic targets at each stage, see [what a good golf score is](../good-golf-score/index.html), and keep our [golf terms](../golf-terms/index.html) list handy.

## What is a par-3 course?

A par-3 course has only par-3 holes. These short courses are perfect for beginners: they're quicker, cheaper and let you practise short shots without needing a driver.

## Playing to your own par

Few beginners score par, so set a personal par instead, such as a bogey on every hole, and track it as your [golf handicap](../golf-handicap/index.html) develops.

Forgiving irons from our [best golf clubs for beginners](../../gear/best-golf-clubs-for-beginners/index.html) list make par 3s far less scary, and cheap, durable [golf balls for beginners](../../gear/best-golf-balls-for-beginners/index.html) mean a lost ball on a long par 5 won't sting.

Chipping into a [golf net](../../gear/best-golf-nets/index.html) at home is the fastest way to save strokes, and a [golf scramble](../golf-scramble/index.html) is a relaxed way to see a par 5 played well.
""",
 faqs=[("What is par for 18 holes?","Most 18-hole courses have a par of 70, 71 or 72."),
       ("What does even par mean?","Even par means your score equals par, for example 72 on a par-72 course."),
       ("What is par for 9 holes?","Usually 35 or 36, roughly half of the 18-hole total.")],
 related=[5,7,19,1])

page(id=7, sec="rules", slug="what-is-a-bogey", type="article",
 title="What is a bogey in golf?",
 desc="A bogey is one stroke over par on a hole. Learn double and triple bogeys, why bogey golf is a great beginner target, and where the word came from.",
 photo="Photo: golfer marking a scorecard on the green",
 answer="A **bogey** is a score of one stroke over par on a single hole. On a par 4, a bogey is a 5.",
 body="""
## Bogey scores at a glance

| Score | Par 3 | Par 4 | Par 5 |
| --- | --- | --- | --- |
| Bogey (+1) | 4 | 5 | 6 |
| Double bogey (+2) | 5 | 6 | 7 |
| Triple bogey (+3) | 6 | 7 | 8 |

Four over par is a quadruple bogey. Golfers also call any very big number on a hole a "snowman" (an 8) or simply "a big number".

## "Bogey golf" is a great goal

A **bogey golfer** averages one over par per hole, which works out to about 90 on a par-72 course. Breaking 90 is a milestone many recreational players chase for years, so a bogey isn't a bad score at all. It's a sign you're playing solid golf.

For a brand-new golfer, a realistic starting target is double bogey on every hole (about 108). Once you're there, start chasing bogeys.

## Where the word came from

In 1890s Britain, the "Bogey Man" from a popular song became golf slang for an imaginary opponent who always scored a steady, good number. That "bogey score" was originally what we now call par. When par became the standard, Americans started using bogey to mean one over par, and that meaning stuck worldwide.

## How to make more bogeys (and fewer doubles)

1. **Take your medicine.** After a bad shot into trees, chip back to the fairway instead of trying a hero shot.
2. **Aim for the middle of the green**, not the flag.
3. **Avoid three-putts.** Lag long putts close rather than charging them past.
4. **Know your distances.** Many beginners come up short because they pick the club for their best shot, not their average one.

Soft [golf balls for beginners](../../gear/best-golf-balls-for-beginners/index.html) and comfortable [golf shoes](../../gear/best-golf-shoes-for-beginners/index.html) won't fix your swing, but they make a long round more enjoyable. Slower swingers should look at [balls for seniors](../../gear/best-golf-balls-for-seniors/index.html).

## Related terms

[Par](../what-is-par/index.html) · [Birdie](../what-is-a-birdie/index.html) · [What is a good golf score?](../good-golf-score/index.html)

See our full list of [golf terms](../golf-terms/index.html), and what counts as a [good golf score](../good-golf-score/index.html) for bogey golfers.

## Turning bogeys into pars

Most bogeys come from a missed green followed by a chip and two putts.

Our guide on [how to hold a golf club](../../how-to/how-to-hold-a-golf-club/index.html) fixes the grip problems behind many wild approach shots, and [how to stop topping the golf ball](../../how-to/how-to-stop-topping-the-golf-ball/index.html) covers the most common beginner miss.

A [golf handicap](../golf-handicap/index.html) of around 18 means bogey golf: one over par on every hole. On the other side of par sit birdies, an [eagle in golf](../what-is-an-eagle/index.html) and the rare [albatross in golf](../what-is-an-albatross/index.html).

If you walk your rounds, a [lightweight golf bag](../../gear/best-lightweight-golf-bags/index.html) keeps your legs fresh for the back nine.
""",
 faqs=[("What is a double bogey?","A double bogey is two over par on a hole, such as a 6 on a par 4."),
       ("What is bogey golf?","Bogey golf means averaging one over par per hole, which is about 90 on a par-72 course."),
       ("Is a bogey bad in golf?","No. For most recreational golfers a bogey is a good score. Even good amateurs make several per round.")],
 related=[6,19,5,4])

page(id=8, sec="rules", slug="what-is-an-eagle", type="article",
 title="What is an eagle in golf?",
 desc="An eagle is two strokes under par on a single hole. Here's what it takes on each type of hole, how rare it is, and the difference from a double eagle.",
 photo="Photo: long iron approach shot landing near the flag on a par 5",
 answer="An **eagle** is a score of two strokes under par on a single hole. Most eagles happen on par 5s, where the player reaches the green in two shots and holes the putt for a 3.",
 body="""
## Eagle scores by hole

| Hole | Eagle score | How it usually happens |
| --- | --- | --- |
| Par 3 | 1 | A hole-in-one |
| Par 4 | 2 | Holing the second shot, or driving the green and one-putting |
| Par 5 | 3 | Two shots to the green, one putt |

## Why "eagle"?

It follows the American bird theme that started with the [birdie](../what-is-a-birdie/index.html) around 1900. An eagle is a bigger, rarer bird, so it became the name for two under par.

## Eagle vs double eagle

A **double eagle** is three under par, not four. Its other name is an [albatross](../what-is-an-albatross/index.html). The confusing name comes from "double" referring to the two-under eagle plus one more, so stick with albatross to avoid confusion.

## How rare is an eagle?

For tour professionals, eagles come a few times every handful of rounds, mostly on par 5s. For recreational golfers they're rare: many play for years before making one. The most likely route for an amateur is a hole-out from off the green, or a hole-in-one on a par 3.

Even at [the majors](../golf-majors/index.html), eagles are rare enough to make the highlights; [scratch golfers](../scratch-golfer/index.html) make only a handful a season.

## How to give yourself an eagle chance

- **Play par 5s you can reach in two.** Forward tees make this realistic.
- **Get the ball on the fairway first.** You can't go for a par 5 in two from the trees.
- **Work on your long putts.** Eagle putts are often from 20 to 40 feet.

## How eagles happen

Most eagles come on par 5s, where a long drive sets up a second shot onto the green.

A forgiving pick from our [best driver for beginners](../../gear/best-driver-for-beginners/index.html) guide helps more than anything, and a [budget launch monitor](../../gear/best-budget-launch-monitors/index.html) tells you how far you really carry each club.

In a [golf scramble](../golf-scramble/index.html), teams make eagles far more often, because everyone plays from the best drive. One shot worse than par is a [bogey in golf](../what-is-a-bogey/index.html).
""",
 faqs=[("Is an eagle better than a birdie?","Yes. A birdie is one under par and an eagle is two under par."),
       ("What is an eagle on a par 4?","An eagle on a par 4 is a score of 2."),
       ("Is a hole in one an eagle?","On a par 3, yes. A hole-in-one on a par 3 is two under par, which is an eagle.")],
 related=[9,5,6,1])

page(id=9, sec="rules", slug="what-is-an-albatross", type="article",
 title="What is an albatross in golf?",
 desc="An albatross, or double eagle, is three under par on a single hole. Find out how it happens, how rare it is and the even rarer condor.",
 photo="Photo: fairway wood second shot on a long par 5, ball in flight",
 answer="An **albatross** is a score of three strokes under par on a single hole. In the US it's often called a **double eagle**. It usually means holing your second shot on a par 5, or making a hole-in-one on a par 4.",
 body="""
## Albatross scores

| Hole | Albatross score | What it takes |
| --- | --- | --- |
| Par 4 | 1 | A hole-in-one, usually on a short par 4 |
| Par 5 | 2 | Holing your second shot |
| Par 6 (rare) | 3 | Three shots, no putts |

You can't make an albatross on a par 3, because three under par would be zero.

## How rare is it?

Very. An albatross is far rarer than a hole-in-one, because it needs both a long, accurate shot and luck. Even among tour professionals, only a handful happen each season worldwide, and many famous players have never made one. Golf media often call it the rarest score in the game.

Only a few albatrosses have ever been made at [the majors](../golf-majors/index.html). For the other bird names, see [what is a birdie](../what-is-a-birdie/index.html) and our full list of [golf terms](../golf-terms/index.html).

## Albatross or double eagle?

Same score, different name. "Albatross" is used around the world and keeps the bird theme of birdie and eagle. "Double eagle" is common in the US. The famous early example is Gene Sarazen's double eagle at the 1935 Masters, often called "the shot heard round the world".

## Is there anything rarer?

Yes: a **condor**, four under par on one hole. That means a hole-in-one on a par 5, which has only been recorded a few times, usually on very short, dog-leg or downhill par 5s.

## Every bird score

| Name | Under par |
| --- | --- |
| [Birdie](../what-is-a-birdie/index.html) | 1 |
| [Eagle](../what-is-an-eagle/index.html) | 2 |
| Albatross / double eagle | 3 |
| Condor | 4 |

## Chasing the rarest score

An albatross needs a long, accurate drive and a near-perfect second shot, so it's mostly a pro's score.

For the rest of us, a realistic goal is a [good golf score](../good-golf-score/index.html) for your level, and even a [scratch golfer](../scratch-golfer/index.html) may never make one.

Practising full swings into a [golf net](../../gear/best-golf-nets/index.html) builds the speed you'd need, and a [home golf simulator](../../gear/best-golf-simulator-for-home/index.html) lets you try famous par 5s without leaving the house.
""",
 faqs=[("Is an albatross the same as a double eagle?","Yes. Both mean three under par on one hole."),
       ("Can you get an albatross on a par 3?","No. Three under par on a par 3 would be a score of zero."),
       ("What is rarer, an albatross or a hole in one?","An albatross is much rarer than a hole-in-one.")],
 related=[8,5,1,6])

page(id=10, sec="rules", slug="scratch-golfer", type="article",
 title="What is a scratch golfer?",
 desc="A scratch golfer has a handicap of zero and can shoot par on a rated course. Here's the official definition, how good that really is, and how rare it is.",
 photo="Photo: low-handicap player putting on a fast green",
 answer="A **scratch golfer** is a player with a handicap of zero, meaning they can play to par on a rated course. Very few golfers ever get there: it's commonly estimated that only around 1 to 2% of handicapped golfers are scratch or better.",
 body="""
## The official definition

Under the course rating system used by the USGA, a scratch golfer is a player who can play to a Course Handicap of zero on any rated course. For rating purposes:

| | Male scratch golfer | Female scratch golfer |
| --- | --- | --- |
| Average tee shot | About 250 yards | About 210 yards |
| Can reach in two shots | A 470-yard hole | A 400-yard hole |

## How good is that really?

Very good. A scratch golfer typically shoots in the low to mid 70s on a normal course, hits most greens in regulation and rarely makes worse than bogey. They're a step below tour professionals, who usually carry "plus" handicaps (better than zero).

For perspective, most women's equipment is built for the much wider range of everyday golfers; see the [best golf clubs for women](../../gear/best-golf-clubs-for-women/index.html). Even scratch players rarely make an [eagle](../what-is-an-eagle/index.html), and many never play in [the majors](../golf-majors/index.html). For most golfers, a [good golf score](../good-golf-score/index.html) is far more modest.

## Where does the word come from?

"Scratch" comes from old racing, where the best competitor started from a line scratched on the ground and everyone else got a head start. In golf, the scratch player gives strokes to everyone else.

## Plus handicaps

A golfer better than scratch has a **plus handicap**, written like +2. In a handicap event they add strokes to their score rather than subtracting them.

## How long does it take to become scratch?

For most adults, it never happens, and that's fine. Players who do get there typically practise several times a week for many years. If you're new, more useful goals are breaking 100, then 90 and then 80. See [what a good golf score is](../good-golf-score/index.html) for realistic milestones.

## Practice on the road to scratch

Scratch golfers practise far more than they play. A [budget launch monitor](../../gear/best-budget-launch-monitors/index.html) and a [home golf simulator](../../gear/best-golf-simulator-for-home/index.html) let you work on distances every week, whatever the weather.

Most low handicappers play a premium ball, but until you're in single figures, [golf balls for beginners](../../gear/best-golf-balls-for-beginners/index.html) cost less and do the job.

Count your [birdies in golf](../what-is-a-birdie/index.html) as well as your total, and don't expect an [albatross in golf](../what-is-an-albatross/index.html): even scratch players rarely see one.
""",
 faqs=[("What does scratch golfer mean?","It means a golfer with a handicap of zero, who can shoot par on a rated course."),
       ("What score does a scratch golfer shoot?","Usually around par, in the low to mid 70s on a typical course."),
       ("What percentage of golfers are scratch?","Commonly quoted figures put it at around 1 to 2% of golfers who hold a handicap.")],
 related=[4,19,6,1])

page(id=11, sec="rules", slug="golf-scramble", type="article",
 title="Golf scramble rules explained",
 desc="In a golf scramble every player hits, the team picks the best shot and everyone plays from there. Here's how it works, common variations and tips.",
 photo="Photo: four golfers in a team huddle on the tee",
 answer="A **golf scramble** is a team format where every player hits a shot, the team picks the best one, and everyone plays their next shot from that spot. You repeat this until the ball is holed. It's the most popular format for charity days and company outings, and it's perfect for beginners.",
 body="""
## How a scramble works, step by step

1. **Everyone tees off.**
2. **Pick the best drive.** The team chooses whichever ball is in the best position.
3. **Everyone plays from there.** Each player places their ball within a club length of the chosen spot (no nearer the hole, and in the same type of area: fairway stays fairway, rough stays rough).
4. **Pick the best again.** Repeat until a ball is holed.
5. **Record one team score** for the hole.

Teams are usually four players, sometimes two or three.

## Common scramble rules

These vary by event, so always check the local rules sheet.

The usual courtesies still apply in a scramble; see [golf etiquette for beginners](../../how-to/golf-etiquette-for-beginners/index.html).

Most clubs also expect players to follow the usual [dress code](../../how-to/what-to-wear-golfing/index.html) at scramble events, even social ones.

- **Minimum drives:** each player's drive must be used a set number of times, often 2 to 4 times per round, so the long hitter can't take every tee shot.
- **Putting order:** everyone putts from the chosen spot. Once a putt drops, the hole is over.
- **Handicaps:** team handicaps are often a percentage of each player's handicap combined.
- **Mulligans:** charity events often sell mulligans (do-over shots) to raise money.

## Scramble variations

| Format | How it differs |
| --- | --- |
| Texas scramble | Usually the same as a standard scramble with a minimum-drive rule; the name varies by region |
| Florida scramble | The player whose shot is chosen sits out the next shot |
| Shamble | Pick the best drive, then everyone plays their own ball into the hole |
| Ambrose | The name for a scramble with handicaps in Australia and New Zealand |

## Why scrambles are great for beginners

- You can play alongside experienced golfers without slowing anyone down.
- Your bad shots don't count unless the team uses them.
- Team scores are low, often well under par, which is fun.
- Your putts matter: a beginner who holes one is a hero.

Scrambles also move quickly, which helps with [pace of play](../../how-to/how-long-does-golf-take/index.html), and they're a gentle way to [start playing golf](../../how-to/how-to-start-playing-golf/index.html).

## Tips to help your team

- **Hit it straight, not far.** A safe ball in the fairway lets the long hitters swing freely.
- **Putt first on the line** if your team wants to see the break.
- **Play quickly.** Ready golf keeps the event moving.

Team handicaps keep scrambles fair, so even a mixed group of beginners and a [scratch golfer](../scratch-golfer/index.html) can compete.

## Getting ready for a scramble

Bring a legal set (our guide to [how many clubs are in a golf bag](../../how-to/how-many-clubs-in-a-golf-bag/index.html) explains the limit) and a dozen [golf balls for beginners](../../gear/best-golf-balls-for-beginners/index.html), because you'll hit plenty.

Event days are long, so comfortable [golf shoes for beginners](../../gear/best-golf-shoes-for-beginners/index.html) matter, and if carts are provided, a cart bag from our [best golf bags for men](../../gear/best-golf-bags-for-men/index.html) list keeps everything to hand. On foot, a [lightweight golf bag](../../gear/best-lightweight-golf-bags/index.html) is easier.

Because the team always plays its best shot, a [birdie in golf](../what-is-a-birdie/index.html) is far more common in a scramble.
""",
 faqs=[("What is a scramble in golf?","A team format where everyone hits, the team picks the best shot and all players play from that spot until the ball is holed."),
       ("How many people are on a golf scramble team?","Usually four, although two and three-person scrambles are also common."),
       ("What is a good score in a 4-person scramble?","Winning teams often finish 10 to 20 under par, depending on the course and handicaps used.")],
 related=[1,2,13,4])

page(id=12, sec="rules", slug="golf-majors", type="article",
 title="What are the 4 majors in golf?",
 desc="The four men's majors are the Masters, the PGA Championship, the U.S. Open and The Open Championship. Here's when each is played and what makes it special.",
 photo="Photo: crowd lining a fairway at a championship event",
 answer="The four men's **major championships** are the **Masters**, the **PGA Championship**, the **U.S. Open** and **The Open Championship** (often called the British Open). They're the most important tournaments in professional golf, and winning all four in a career is called the **career Grand Slam**.",
 body="""
## The four majors at a glance

| Major | Usually played | Venue | What makes it special |
| --- | --- | --- | --- |
| The Masters | April | Augusta National, Georgia | The only major played on the same course every year. Winner gets the green jacket |
| PGA Championship | May | Rotates around the US | Run by the PGA of America; strong field of tour pros |
| U.S. Open | June | Rotates around the US | Known for very tough setups and high winning scores |
| The Open Championship | July | Rotates around UK links courses | The oldest major, first played in 1860. Winner gets the Claret Jug |

## The Grand Slam

- **Grand Slam:** winning all four majors in one calendar year. No man has done it with the modern four majors.
- **Career Grand Slam:** winning each major at least once. Only six men have done it: Gene Sarazen, Ben Hogan, Gary Player, Jack Nicklaus, Tiger Woods and Rory McIlroy, who completed it at the 2025 Masters.
- **"Tiger Slam":** Tiger Woods held all four titles at the same time across 2000 and 2001.

## Women's majors

Women's professional golf has **five** majors:

Inspired to play yourself? Our guide to the [best golf clubs for women](../../gear/best-golf-clubs-for-women/index.html) covers the easiest sets to start with.

1. The Chevron Championship
2. U.S. Women's Open
3. KPMG Women's PGA Championship
4. The Evian Championship
5. AIG Women's Open

## Senior majors

The over-50 Champions Tour also has its own set of senior majors, including the U.S. Senior Open and the Senior PGA Championship.

Senior professionals often switch to softer shafts and more lofted clubs, the same changes we recommend in the [best golf clubs for seniors](../../gear/best-golf-clubs-for-seniors/index.html).

## Why majors matter to you as a beginner

Watching majors is one of the best free golf lessons there is. Notice how pros pick conservative targets, take their time over putts and recover calmly from bad shots. Those habits work at every level.

Watching the majors is a great way to learn the [golf terms](../golf-terms/index.html) you'll hear on the course, from a [birdie](../what-is-a-birdie/index.html) to the rare [albatross](../what-is-an-albatross/index.html). Tour players also follow a strict [dress code](../../how-to/what-to-wear-golfing/index.html), which is a good guide for what to wear at your own club.

## Play like the pros, at your level

Tour players carry the full 14 clubs, but beginners need fewer; see [how many clubs are in a golf bag](../../how-to/how-many-clubs-in-a-golf-bag/index.html).

The pros' equipment is built for very fast swings, so most amateurs do better with the [best golf clubs for beginners](../../gear/best-golf-clubs-for-beginners/index.html).

Tour staff bags are heavy too; for weekend golf, the [best golf bags for men](../../gear/best-golf-bags-for-men/index.html) are lighter and cheaper, and a [lightweight golf bag](../../gear/best-lightweight-golf-bags/index.html) is easier still if you walk.

Watch how the pros reach a par 5 in two for an [eagle in golf](../what-is-an-eagle/index.html).
""",
 faqs=[("What month is the Masters?","The Masters is played every April at Augusta National Golf Club in Georgia."),
       ("Which is the oldest golf major?","The Open Championship, first played in 1860."),
       ("How many majors are there in women's golf?","Five: the Chevron Championship, U.S. Women's Open, KPMG Women's PGA Championship, the Evian Championship and the AIG Women's Open.")],
 related=[1,10,4,19])

page(id=19, sec="rules", slug="good-golf-score", type="article",
 title="What is a good golf score?",
 desc="What counts as a good golf score depends on your level. Here are realistic score milestones for beginners and the average recreational golfer.",
 photo="Photo: completed scorecard on a cart seat",
 answer="For most recreational golfers, **breaking 100** on 18 holes is the first big milestone, **breaking 90** is a good score and **breaking 80** puts you among the best amateurs. On a par-72 course, many sources put the average recreational golfer somewhere around 90 to 100.",
 body="""
## Score milestones on a par-72 course

| 18-hole score | What it means |
| --- | --- |
| 120+ | First rounds. Totally normal |
| 100 to 119 | Beginner making steady progress |
| Under 100 | First big milestone. You're a "golfer" |
| Under 90 | A good recreational player, roughly [bogey golf](../what-is-a-bogey/index.html) |
| Under 80 | Low-handicap territory. A small minority of golfers get here regularly |
| Around 72 | [Scratch golf](../scratch-golfer/index.html) |

At the top end, a [scratch golfer](../scratch-golfer/index.html) shoots around par; a single [birdie](../what-is-a-birdie/index.html) in a round is a milestone for most beginners.

## What's a good score for 9 holes?

Halve the numbers above. Under 50 for 9 holes is a great early goal for a beginner, and under 45 is a sign you're ready to break 90 over 18.

Nine holes usually take about two hours ([see typical round times](../../how-to/how-long-does-golf-take/index.html)), which makes them a great place to start.

## What's a good score for a beginner?

In your first season, don't fixate on the total. Better measures are:

A [scramble](../golf-scramble/index.html) is a fun way to score well while you learn, and even the pros in [the majors](../golf-majors/index.html) make bogeys. If you're just setting out, start with [how to start playing golf](../../how-to/how-to-start-playing-golf/index.html).

- Fewer lost balls than last time
- Fewer three-putts
- More holes at double bogey or better

A simple personal par is to treat every hole as one or two shots longer than its real par. Your "par" for a 72 might be 90 or 108, which makes the round more fun and gives you something to beat.

## How to lower your score quickly

1. **Play the right tees.** Forward tees make the game easier and faster.
2. **Fix the big numbers first.** Most strokes for beginners are lost on a few disaster holes. Avoid penalties and aim for the fat part of the fairway and green.
3. **Short game practice.** Half your strokes are within 50 yards of the hole.
4. **Use the right equipment.** Forgiving clubs and soft, cheap balls help. See our [best golf clubs for beginners](../../gear/best-golf-clubs-for-beginners/index.html) and [best golf balls for beginners](../../gear/best-golf-balls-for-beginners/index.html).

The right equipment helps too: a [forgiving beginner set](../../gear/best-golf-clubs-for-beginners/index.html) and soft [golf balls for beginners](../../gear/best-golf-balls-for-beginners/index.html).

## Track your progress with a handicap

Once you're posting scores, a [handicap](../golf-handicap/index.html) tells you how you're improving round to round.

## Lowering your score

The quickest wins are the basics: [how to hold a golf club](../../how-to/how-to-hold-a-golf-club/index.html) and [how to stop topping the golf ball](../../how-to/how-to-stop-topping-the-golf-ball/index.html) fix the shots that cost beginners the most.

If your swing is slowing down, low-compression [golf balls for seniors](../../gear/best-golf-balls-for-seniors/index.html) add distance and the [best golf clubs for seniors](../../gear/best-golf-clubs-for-seniors/index.html) do the same for your irons. Between rounds, practise with a [golf net](../../gear/best-golf-nets/index.html) or a [budget launch monitor](../../gear/best-budget-launch-monitors/index.html) at home.
""",
 faqs=[("What is a good golf score for 18 holes?","For an average golfer, anything under 90 is a good score. Under 100 is a strong milestone for beginners."),
       ("What is the average golf score?","Many sources put the average recreational golfer at around 90 to 100 strokes on a par-72 course."),
       ("Is 100 a good golf score?","Breaking 100 is a major milestone. Most new golfers take a season or more to get there.")],
 related=[4,7,10,3])
