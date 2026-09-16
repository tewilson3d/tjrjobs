# Sheet 6 — Design + Design Implementation (Greg Peng)

**Sep 10, 1:00–2:00 · session 6 of 6.** Greg Peng, Sandbox Gameplay Director.

## F1. A designer sketches a stretchy grab-and-bonk move. How do you make it playable quickly?

I'd start by finding out what we need to learn from the prototype: whether the grab feels responsive, whether the opponent can read it, or whether the motion is fun. Then I'd work with design, animation, and engineering to build the smallest playable version that answers that question.

I'd reuse the existing character and ability setup, adapt the rig where needed, and use rough animation and effects. We'd play it together and adjust the timing, reach, and response before spending time on polish.

At Riot, our character prototype process got a rough model, rig, run, and attack into the game in roughly three and a half to four days. That let design and the art director play the character while final asset work continued.

### What if the new skeleton or gameplay code cannot be ready in time?

I'd look for a simpler version using what we already have. If an existing character can test the timing and interaction, we can learn something useful before the new rig is ready.

If the missing feature is essential to the test, I'd explain that dependency and agree on a realistic schedule. I don't want the team judging an idea from a prototype that can't demonstrate it properly.

## F2. How do rigs and animation help players read a character's actions?

I start with what the player needs to recognize: who the character is, what they're about to do, where the action will land, and when it ends. I work with animation on clear silhouettes, anticipation, contact, and recovery, and build controls that make those poses easy to create and change.

Then we review the character at the actual game camera, with other characters and effects on screen. A pose that looks clear in Maya can disappear during a fight.

On League, I built champion rigs with squash and stretch, including a stretchy-arm setup that stayed within the bone budget. I also animate with my own rigs so I can find the problems an animator would run into.

### What if a skin changes the silhouette or apparent reach?

I'd compare the skin with the original during gameplay and check whether players can still recognize the action and judge its reach. I'd work with design and animation to keep the visual contact and timing consistent with the actual interaction.

A skin can look different, but it shouldn't mislead the player about what will hit them.

## F3. How do you work with design and engineering on hit-stop, knockback, and recovery?

I'd start with the response design wants the player to feel. Then we'd agree on how gameplay, animation, and effects produce that response together.

For hit-stop, we'd define what pauses and for how long. For knockback, we'd agree on direction, strength, collision, and how much control the player retains. For recovery, we'd make sure the animation clearly communicates when the player can act again.

My work would cover the rig, animation setup, and supported ability behavior, in partnership with engineering on the gameplay rules. We'd test hits, misses, cancellation, and interruptions so the move stays understandable outside the ideal case.

### The character looks ready before the player can act. What do you change?

I'd review that moment with design and animation to find the mismatch. We might need to change the recovery timing, adjust the pose, or add a clearer transition back to control.

I'd compare the versions in gameplay and choose the one that communicates the rule clearly while preserving the intended feel.

## F4. How do you preserve character expressiveness while keeping interactions understandable?

I want animators to have room to exaggerate, while making sure the player understands what the action does. I'd check the reach, contact, and recovery with design in the actual game.

For a stretchy grab, that means comparing where the hand appears to go with where the grab actually connects. We'd agree on which parts of the motion affect gameplay and which parts provide expression.

On League, I built a stretchy-arm setup using a small bone budget. That kind of problem is what I enjoy: finding a technical solution that supports the character's personality and works within the game's constraints.

## F5. How do you contribute to playtests and debriefs?

I think of myself as a game developer first and a technical artist second. In a playtest, I pay attention to what feels fun, frustrating, confusing, or disconnected, and I contribute that feedback as a player.

I'd describe the moment clearly before diagnosing it. For example, “I pressed dodge here and couldn't tell why it failed.” Then I'd discuss what was intended and whether the problem was the rule, the implementation, or the feedback.

I'd help the team try a specific change and play it again. My technical background helps me turn feedback into something we can test, but I don't assume every problem needs a technical solution.

### What if players dislike something the team loves?

I'd try to understand what the players are reacting to. They might dislike the idea, or they might not understand it because the controls or feedback are getting in the way.

I'd work with design on a focused change that helps us tell the difference, then test it again. If the experience still isn't working, I'd support changing or dropping it based on what we're learning.

## F6. Tell me about something you built that affected game feel.

On Valorant, I built a runtime rig in Unreal 4 that drove recoil, lean, and most first-person actions. This was before Control Rig existed, so I built the runtime support we needed inside the engine.

My contribution was the system driving those character and weapon responses. Design and animation shaped the intended behavior, and the rig supported its presentation in the game. The rigging systems I built survived through to launch.

That's the kind of work I enjoy: using technical art to contribute directly to what the player sees and feels when they interact with the game.

## F7. How do you let designers tune and build content without waiting on you?

I'd watch how they're building and testing a feature, then identify the changes they keep needing help with. I'd expose those settings through the team's existing tools, with clear names, useful defaults, and a simple way to reset them.

The goal is for a designer to change something, play it, and compare the result without needing me for each iteration. I'd have them use the tool on their own, fix the friction they encounter, and leave a short example or walkthrough.

I've built artist-facing tools with that approach, and I've built abilities on top of core GAS Blueprints authored by engineers. I'd apply the same principle here: make the common work easy while keeping it connected to the team's existing systems.

### How would you approach this if the team uses GAS?

I'd first understand the ability framework engineering has already provided and how designers are expected to use it. Then I'd build the animation and content workflow around that, exposing the settings they need without creating a competing system.

That's consistent with my GAS experience: building abilities on an engineer-authored foundation.

## F8. A designer wants something you think is too costly or won't work. What do you do?

I'd first understand the player experience they're trying to create. Then I'd explain the actual constraint and offer options: a smaller prototype, a different implementation using existing systems, or the full version with its dependencies and cost.

If a quick test can resolve the disagreement, I'd build it with the people involved and compare the results. I'd bring engineering or animation into the conversation when the decision affects their work.

Once we agree on a direction, I'd support it and make sure production understands the impact on the schedule. My job is to help the team find a workable way to achieve the intent.

### What if they choose a different approach from yours?

I'd explain my recommendation and the tradeoffs clearly, then support the agreed decision. If new evidence shows a problem, I'd bring it back to the team with something concrete we can evaluate.

### What if the request arrives just before a playtest?

I'd find out whether the change is essential to what we're testing. If it is, I'd look for the smallest reliable implementation and explain what else would need to move. If it can wait, I'd keep the build stable and schedule it for the next iteration.

## F9. How do you handle a prototype that isn't working?

I'd go back to what we wanted to learn and check whether the prototype gave the idea a fair test. A broken input or missing reaction can make a promising interaction feel bad, so I'd separate those issues from problems with the idea itself.

Then I'd work with the team to decide whether to fix the test, simplify the idea, or stop. The time we've already spent shouldn't be the reason we keep going.

I'd explain what we learned and carry that into the next prototype. A prototype is useful when it helps us make a better decision, even if the decision is to move on.

### How do you explain that to someone invested in the idea?

I'd acknowledge what they were trying to achieve and the work they've put into it. Then I'd describe the specific result we're seeing and discuss whether a smaller change could preserve the part that matters most.

I'd keep the conversation focused on the experience we're building and the evidence from playing it.

## F-T1. What does this tuning table suggest about the design?

In the sample I reviewed, the player speed was 600 and the NPC speed was 200. That suggests the player may be able to create distance and kite enemies, but I'd test that against the actual movement, level layout, and enemy behavior.

The recorded spawn settings were three enemies every five seconds, with a cap of twenty. I'd look at whether that produces interesting pressure or simply crowds the player.

The projectile speed was 2500 with a two-second lifespan. On a straight, unobstructed path at constant speed, that's 5000 world units of travel. I'd check the actual behavior in play because collisions and bounces can change the result. Then I'd change one relevant setting with design and compare how it affects movement choices and pressure.

## F-T2. What behavior might the streak system encourage?

The sample's streak settings suggest a reward for keeping kills flowing: the multiplier rises with kills and drops during quiet periods. I'd test whether that creates enjoyable risk-taking or makes necessary repositioning feel like a punishment.

I'd also check whether players understand when the streak increases or starts to fall. The visual indicator needs to communicate that clearly, including for players who don't notice the color change.

Those are hypotheses from the settings. I'd play it and check the update logic before claiming exactly how it behaves.

## F-T3. Dash follows movement input rather than aim. Is that a bug or a feature?

It could be intentional. Moving one way while aiming another lets the player retreat or dodge without turning away from a target.

I'd confirm the intended behavior with design and test standing still, diagonal movement, and repeated presses. I didn't find a cooldown on the path I inspected, but I'd check the rest of the system before calling the dash unlimited.

If it feels wrong, I'd compare a movement-directed and an aim-directed version in play, then tune the one that best supports the intended controls.

## F-T4. Projectiles bounce off walls and disappear on enemy hits. Would you keep that?

I'd keep it if the ricochets create useful aiming choices and players can understand what will happen. I'd test bank shots, narrow spaces, and groups of enemies to see whether it adds interesting play or just visual confusion.

The sample's behavior suggests those possibilities, but I'd check the collision rules and lifespan before assuming everything a projectile can hit.

If we change the rule, I'd agree on the intended behavior with design and test the interactions it affects. A small change in the graph can have a much larger effect on how the game plays.
