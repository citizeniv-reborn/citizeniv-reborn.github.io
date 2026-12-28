AI and groups
How to make a ped walk, fight, speak and follow somebody.

## Walk

```lua
TaskGoStraightToCoord(ped, x, y, z, movetype, -1)
TaskGoToCoordAnyMeans(ped, x, y, z, movetype, -1)
```

The first one goes in a straight line. The second one finds its own way, but doesn't work on custom maps without navmeshes. `movetype` sets the pace: a higher number is faster.

## Fight

```lua
TaskCombat(ped, target)

if IsPedInCombat(ped) then
	-- he is attacking somebody right now
end
```

A ped gets scared and runs away by default. This makes him fearless:

```lua
local dm = LoadCombatDecisionMaker(10)
SetDecisionMakerAttributeTargetLossResponse(dm, 0)
SetDecisionMakerAttributeCaution(dm, 2)
SetCombatDecisionMaker(ped, dm)
```

`SetDontActivateRagdollFromPlayerImpact(ped, true)` keeps him on his feet when a player pushes him.

## Speak

```lua
RequestAmbientAudioBank('M_ZOMBIE')
SetAmbientVoiceName(ped, 'M_ZOMBIE')
```

## Groups

Members follow the leader:

```lua
local group = CreateGroup(false, true)
SetGroupLeader(group, GetPlayerChar(-1))
SetGroupMember(group, ped)
SetCharNeverLeavesGroup(ped, true)
```

| Function | What it does |
|---|---|
| `CreateGroup(false, true)` | Creates a group and returns its number |
| `SetGroupLeader(group, ped)` | Sets the leader |
| `SetGroupMember(group, ped)` | Adds a member |
| `SetCharNeverLeavesGroup(ped, set)` | `true`: he stays in the group. `false`: he leaves it when the leader is too far |
| `RemoveCharFromGroup(ped)` | Takes a ped out |
| `RemoveGroup(group)` | Removes the group |
