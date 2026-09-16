# Sheet 5 — Engineering (Dimitri Sid)

**Sep 10, 11:00–12:00 · session 5 of 6.**

## E1. Define the art–engineering contract for skeletal characters on UE5.

I'd agree on four things: asset standards, performance budgets, ownership, and validation.

Asset standards cover skeleton structure, naming, sockets, material slots, and import settings. Budgets cover geometry, bones, textures, and runtime cost at each LOD. I'd own the rigging and content pipeline, work with animation and engineering on the Animation Blueprint structure, and agree with engineering on movement and gameplay requirements.

Then I'd put those rules into tools so artists get clear feedback before a bad asset reaches the build. The goal is for the pipeline to work without someone having to explain the rules every time.

### How do you keep source assets and imported assets in sync?

I treat the Maya file as the source of truth and the FBX as a disposable export. Reimport should regenerate the FBX from the source, so we can reproduce exactly what goes into the game. People shouldn't be making fixes in an intermediate file that aren't reflected in the source.

I'd make that process work the same way for internal artists and vendors, with validation that catches missing sources and incorrect export settings.

## E2. What does tech art need to know about replication and rollback?

I've worked on the animation side of replication: making sure the parameters an Animation Blueprint depends on are replicated, and setting up Blueprints and components to replicate.

Engineering owns the network model. My job is to make the animation work with it. Hit confirmation, damage, and authoritative movement need to follow the agreed gameplay rules. A remote client's animation timing shouldn't independently decide those outcomes.

I'd work with engineering on how animation responds to corrections and interruptions, including root motion and secondary motion. That gives us a clear contract before we build the character systems around it.

### What would you establish before building replicated character content?

I'd establish what state the animation needs, who owns that state, and how it reaches each client. I'd also understand the team's replication system and where they're seeing performance problems.

Then I'd keep the animation data focused on what we actually need and test it with engineering under realistic multiplayer conditions. Any rules for network dormancy or waking actors would be part of that shared setup.

## E3. How would you work with a graphics engineer on stylized rendering?

I'd own the artist-facing workflow: materials, look-development tools, review scenes, and content budgets. The graphics engineer would own renderer changes and the engine-level rendering approach.

If I needed a rendering feature, I'd explain the visual goal, show a representative example, and describe why the existing tools weren't enough. We'd compare solutions at the game camera on the target hardware, with the art director involved in judging the result.

I can profile the game and work on content performance. For engine rendering changes, I'd work with the engineer who owns that system and respect their final technical decision.

## E4. When do you use Python, Blueprint, or C++ for tools?

Python is my first choice for pipeline work: Maya tools, batch processing, import, validation, and reports. Blueprint is useful for artist-facing tools and interactive workflows inside Unreal. I use C++ when I need engine integration, a capability the scripting layer doesn't expose, or performance that justifies it.

I've written Maya and Unreal tooling, including C++ as part of a Maya-to-Unreal environment workflow. Whatever language I use, the code should fit the team's review process and be maintainable by someone besides me.

### Where does AngelScript fit?

I've used AngelScript inside Unreal to edit existing script classes and create new child variants. I like working in readable text, and faster iteration is a strong reason to consider it.

I'd evaluate it with engineering on a real feature: how quickly we can make changes, how well we can debug them, and what it costs to maintain the integration. I'd build on the team's existing setup and experience.

## E5. What's your experience with build health, and what would you set up?

My strongest experience is Perforce and the content pipeline. For Horde and UnrealGameSync, I'd work with the build engineer on the setup and focus on what artists need from it.

I'd want a reliable editor build, clear rules for submitting assets, and automated checks for naming, imports, and broken content. I'd also want regular platform cooks and a repeatable performance scene so we catch problems early.

When something fails, the report should tell the artist which asset failed, why it failed, and how to fix it.

### How would you prove that character content is reproducible?

I'd rebuild the imported content from the checked-in source on a clean machine. That catches missing files, local dependencies, and changes that only exist on someone's workstation.

I'd work with the build engineer to automate that check and make failures easy for the asset owner to resolve.

## E6. How would you budget memory for ten heroes and hub avatars on PS5?

I'd agree on the character memory budget with engineering, then measure a representative character and the worst-case scene. That includes meshes, textures, animation data, physics assets, and the skins players can bring into a match.

I'd size textures and LODs around what players can actually see from the game camera. I'd look for unnecessary materials, duplicated data, and content staying loaded when it isn't needed. I'd also validate folder and asset-path conventions against the platform's build requirements.

The hub needs its own budget because it can show more characters and more customization. I'd track memory as content comes in so we can fix expensive assets before the roster grows around them.

## E7. A team fight causes server spikes. How would you investigate?

I'd reproduce the fight and capture a trace to see where the server is spending its time. I'd look at actor spawning and destruction, character movement, game logic, and replication, then work with engineering on the largest measured cost.

An engineer I spoke with about Supervibe described a server target of thirty updates per second. He said pooling bullets and characters helped with spawning costs, while replication and character movement were major performance concerns.

If we used pooling, I'd make sure reused characters and effects reset properly. Engineering and I would agree on the gameplay and network reset requirements, then measure the improvement and the memory cost of keeping those objects around.

### What's the difference between pooling and network dormancy?

Pooling lets us reuse an object instead of repeatedly creating and destroying it. Network dormancy reduces replication work for actors that aren't changing. They address different costs.

I'd use the profiling results to decide which problem we have, then work with engineering on the object's lifecycle and when it needs to send updates.

## E8. How do you align animation, movement, and gameplay timing?

I'd start with the timing and feel the designers want, then agree with animation and engineering on how we author and execute it. For an attack, that means defining the movement, contact timing, recovery, and what happens if it's interrupted.

You've described the game as animation-driven, so I'd build the character workflow around that approach. We'd agree on how authored motion feeds the movement system and how gameplay confirms the result.

I'd test the full interaction in the game, including interruptions and network corrections, so the animation looks right and the gameplay behaves consistently.

### What's your view on Mover?

An engineer I spoke with is using Mover in his current project and likes its movement prediction and fixed-rate approach. That's something I'd evaluate with the gameplay engineer if movement performance or responsiveness were a problem.

I'd compare it against the team's existing solution using a representative character before recommending a change.

## E9. When would you extend an engine system rather than build something custom?

I'd start with what the existing system already supports and identify the specific gap. I'd prefer a small, maintainable extension when it meets the need, and consider a custom system when the requirements justify the ownership and maintenance cost.

With GAS, I've built abilities on top of core Blueprints authored by engineers, and I've also authored abilities in personal projects. I'd work with engineering on the ability framework and focus on making animation and content authoring straightforward.

The engineer I spoke with described a custom layer over GAS that made upgrades difficult. That's a useful reminder to consider future engine upgrades when choosing how deeply to customize a system.

## E10. What makes you a good engineering partner?

I try to make artists more independent and bring engineering clear, well-understood problems. If a workflow is blocking people, I'll reproduce the issue, explain the impact, and bring a proposed solution or prototype.

I take ownership of the tools and content pipeline, and I involve engineering where the work touches their systems. We agree on responsibilities, review the solution together, and make sure someone else can maintain it.

The same approach applies to vendors: clear expectations, useful feedback, and tools that help everyone deliver to the same standard.

### How do you get people to adopt a new pipeline?

At League, we proposed a texturing workflow that could reproduce the game's look and reduce manual work. The first pitch didn't succeed because the artists were comfortable with their hand-painted process.

Later, I worked with a modeler who was willing to try it. Other artists could see a peer using it and judge the results for themselves, which helped the workflow gain adoption.

That taught me to involve people early, understand what they're concerned about, and demonstrate the benefit in their actual work. A good tool still needs trust and support to become part of the team's process.

## E-T1. How should Blueprints communicate: casts, interfaces, or dispatchers?

I'd use an interface when different types of objects need to receive the same kind of message, a dispatcher when one event needs to notify several listeners, and a cast when I deliberately need a specific class.

In the twin-stick sample I reviewed, interfaces handled interactions between actors. That kept the dependencies simple, but the data being sent still needed validation. A message arriving doesn't guarantee its parameters are correct.

## E-T2. Knockback doesn't work, but the hit effect plays. How do you diagnose it?

I'd trace the hit event through to the knockback calculation. The effect playing gives me a starting point, but I'd still check that the knockback path executes and receives the right data.

In the sample I reviewed, the direction parameter wasn't set. The knockback strength was multiplied by a zero vector, so there was no movement. I'd fix the missing direction and add a check that catches invalid input before it silently fails again.

## E-T3. Where would you look for enemy behavior in an Unreal project?

I'd start with the AIController and follow the system it runs, such as a StateTree or Behavior Tree. I wouldn't assume the behavior is written directly in the controller's graph.

In the twin-stick sample, the behavior lived in a StateTree with movement and waiting states. I'd also check tasks that run every frame to see whether they need constant updates or could respond to an event instead.

## E-T4. Who should destroy an actor?

I'd give one place clear responsibility for the actor's lifetime. Other objects can request that it be consumed or removed, but cleanup should follow that single path.

In the pickup sample, the receiver was responsible for destroying the pickup, which made the interaction depend on another object's implementation. I'd make that responsibility explicit and keep it consistent. With pooling, that same lifecycle would return the actor to the pool instead of destroying it.

## E-T5. Where should game state live?

I'd give each piece of state one clear owner and have other systems read it or request changes through that owner. The UI should display the state rather than maintain its own competing version.

For multiplayer, I'd work with engineering on the split between server-only rules and the state clients need to receive. In Unreal, that commonly involves GameMode for server-side rules and GameState or PlayerState for replicated information.

## E-T6. What was a significant bug you found in the animation sample?

In my review of the Game Animation Sample, I found a traversal path that switched the character to Flying and changed collision, but restored those settings only when the montage completed. The interruption path had no equivalent cleanup.

That creates a risk of leaving the character in the wrong movement and collision state when traversal is interrupted. I'd route completion and interruption through a shared cleanup path, then test both cases.

## E-T7. How do you find dead code and unreachable behavior in Blueprints?

I follow the execution paths and check whether the outputs can actually differ. I also check that temporary state gets reset when an action ends or is interrupted.

In the samples I reviewed, both sides of a sprint check returned Run, a crouch input had no behavior connected, and an aim flag was set on press without being cleared on release. Those problems can look plausible in the graph and still do the wrong thing.

I'd combine that review with focused play tests and add validation where the same mistake could recur across many assets.
