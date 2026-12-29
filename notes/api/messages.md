# Messages and scheduling

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

Delivery order, binding, incoming values, timers and script sends.

- [Command queue and frame order](#command-queue-and-frame-order)
- [Kill notifications and teardown](#kill-notifications-and-teardown)
- [Removing a tree of elements](#removing-a-tree-of-elements)
- [Timer fairness](#timer-fairness)
- [Project inactivity timer](#project-inactivity-timer)
- [Messenger variables and incoming data](#messenger-variables-and-incoming-data)
- [Windows Set assignments](#windows-set-assignments)
- [Script sends and destination](#script-sends-and-destination)
- [Failed If Messenger conditions](#failed-if-messenger-conditions)
- [Write through a message or list](#write-through-a-message-or-list)
- [Binding copied locals](#binding-copied-locals)
- [Reading a variable through .object](#reading-a-variable-through-object)

## Command queue and frame order

Queue Clone and Kill for runtime handling. Before a move or clone, run eligible scheduled work. Deliver queued messages before a waiting move unless a low-level scene transition is pending. Drain moves in order, including moves enqueued by a move. Once cloning begins, further moves wait for the next poll. Default clone visibility waits for the move queue. Kill follows clone processing. In the Windows [posted Get control](../queued-kill.md), the variable remains in scope until the post has been delivered. Keep the regular scene activation barrier and avoid inserting another drain between Kill callbacks. Also revoke notebook policy on platform or project mismatch and gate transition presentation and autoplay. For 2.0 Attrib Set commands, return from this receiver if the named property has no writable reference. Preserve the enclosing message and normal proxy writes. Direct script assignment still uses normal error handling. For Pause (801), Unpause (802) and Toggle Pause (803), update the state on change and post the resulting 801 or 802 to the receiver’s modifiers. Redundant commands send no second notification. See [the IronWorks timers](../player-controls.md#pause-commands).

**Regression** - Run the Relay kill variant in both versions. Require the Report before Kill. Album 00-depart. Enumerate tools at zero delay, reparent one, kill its old owner and verify one visible surviving copy. Compare the [native restore trace](../scheduler.md#native-order). Verify Garden 9f8a8 sends 51, then 19e971 receives Parent Changed before Kill of 1a11a4. In [Painting level 3](../maisy.md#the-placeholder-that-stopped-painting), verify that setting cel on graphic A303 does not prevent 2AF3F forwarding the answer.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:4187](../../patches/engine/01-runtime.patch#L957) | Changed | `CORO_BEGIN_DEFINITION(Structural::StructuralConsumeCommandCoroutine)` |
| [runtime.cpp:5023](../../patches/engine/01-runtime.patch#L1114) | Changed | `bool Runtime::runFrame()` |

## Kill notifications and teardown

[Windows deletion batches](../kill-callbacks.md) begin after pending posts drain. A Kill callback can send immediately. At the next idle boundary, remove queued sends originating in the dying subtree and unlink that one object. Dropping such sends is safe recovery. Both original Windows players crash in that control. Process the remaining kills before moves, clones or surviving posts from the callbacks. Walk forward in the 1.1 kit, backward over a fixed batch in 1.1.2 and backward over a live list in 2.0. Use the normal weak references. Unloading the project clears pending requests.

**Regression** - Compare the Now and Plus exports, the surviving relay and the nested request. World Broke’s Pole ride queues the last of 22 wall removals and repeats the requests on the return trip.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:2918](../../patches/engine/01-runtime.patch#L499) | Removed | `RuntimeObject *RuntimeObject::ParentWriteProxyInterface::resolveObjectParent(RuntimeObject *obj)` |
| [runtime.h:2093](../../patches/engine/01-runtime.patch#L3522) | Removed | `RuntimeObject`<br>`struct ParentWriteProxyInterface { static MiniscriptInstructionOutcome write(MiniscriptThread *thread, const DynamicValue &dest, void *objectRef, uintptr ptrOrOffset); static MiniscriptInstructionOutcome refAttrib(MiniscriptThread *thread, DynamicValueWriteProxy &proxy, void *objectRef, uintptr ptrOrOffset, const Common::String &attrib); static MiniscriptInstructionOutcome refAttribIndexed(MiniscriptThread *thread, DynamicValueWriteProxy &proxy, void *objectRef, uintptr ptrOrOffset, const Common::String &attrib, const DynamicValue &index); private: static RuntimeObject *resolveObjectParent(RuntimeObject *obj); }` |
| [runtime.cpp:3106](../../patches/engine/01-runtime.patch#L500) | Added | `static RuntimeObject *resolveObjectParent(RuntimeObject *obj)` |
| [runtime.h:1891](../../patches/engine/01-runtime.patch#L3488) | Added | `Runtime`<br>`void executeNextKill()` |
| [runtime.h:1890](../../patches/engine/01-runtime.patch#L3487) | Added | `Runtime`<br>`bool inWindowsKillBatch() const` |
| [runtime.cpp:6059](../../patches/engine/01-runtime.patch#L1633) | Added | `bool Runtime::inWindowsKillBatch() const` |
| [runtime.cpp:6064](../../patches/engine/01-runtime.patch#L1638) | Added | `void Runtime::executeNextKill()` |
| [runtime.cpp:5736](../../patches/engine/01-runtime.patch#L1488) | Changed | `void Runtime::executeTeardown(const Teardown &teardown)` |
| [runtime.cpp:8076](../../patches/engine/01-runtime.patch#L2112) | Changed | `void Runtime::queueKillObject(const Common::WeakPtr<RuntimeObject> &obj)` |

## Removing a tree of elements

[Windows removal](../removing-elements.md) delivers 228 only to the target's modifiers. The virtual thread delivers 102 to each element in parent-first order, delivers 2002 down the tree and repeats 102. This includes [sounds](../sound-callbacks.md). Only visual elements change visibility. [Sound removal](../restart-sound.md) stops playback silently before each 102. The callback can restart it. A redundant Stop then stays silent unless playback resumed. Each object is its own source. The 1.1 family sends 102 before hiding, 2.0 hides before 102. The visibility task honors its Boolean argument. It reports 223 only on an actual change. An entry for an object already released with its owner expires before its turn. The modifier branch keeps its existing behavior. [Ordinary scene exit](../scene-sound.md) uses one 102 cascade. MessageDispatch::markSceneEnd() marks a Windows lifecycle delivery, including each separate removal pass. isSceneEnd() lets SendMessageToStructuralCoroutine call stopForRemoval() just before each sound's listeners run. A script sending the same event number does not set the marker.

**Regression** - In the two Tree projects the inner object goes first. Reverse the requests in ScummVM and only A responds to 228. Check source names, an initially hidden container, the two 102 passes and the two World Broke rides. Both Tone exports give IJAaBb on 2002 and IJAaBbBb on 102 with no 202 during removal.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:6105](../../patches/engine/01-runtime.patch#L1700) | Changed | `void Runtime::executeKillObject(RuntimeObject *object)` |
| [runtime.cpp:6080](../../patches/engine/01-runtime.patch#L1654) | Added | `static void queueRemovalPass(Runtime *runtime, Structural *node, EventIDs::EventID event)` |
| [runtime.cpp:6975](../../patches/engine/01-runtime.patch#L1911) | Changed | `CORO_BEGIN_DEFINITION(Runtime::SendMessageToStructuralCoroutine)` |
| [runtime.h:1441](../../patches/engine/01-runtime.patch#L3392) | Added | `MessageDispatch`<br>`bool _sceneEnd = false` |
| [runtime.h:1428](../../patches/engine/01-runtime.patch#L3383) | Added | `MessageDispatch`<br>`void markSceneEnd()` |
| [runtime.h:1429](../../patches/engine/01-runtime.patch#L3384) | Added | `MessageDispatch`<br>`bool isSceneEnd() const` |
| [runtime.cpp:6602](../../patches/engine/01-runtime.patch#L1882) | Changed | `void Runtime::queueEventAsLowLevelSceneStateTransitionAction(const Event &evt, Structural *root, bool cascade, bool relay)` |
| [runtime.h:3132](../../patches/engine/01-runtime.patch#L3818) | Added | `NonVisualElement`<br>`virtual void stopForRemoval() = 0` |
| [elements.h:440](../../patches/engine/06-elements-and-rendering.patch#L2146) | Added | `SoundElement`<br>`void stopForRemoval() override` |
| [elements.cpp:3573](../../patches/engine/06-elements-and-rendering.patch#L1968) | Added | `void SoundElement::stopForRemoval()` |
| [runtime.cpp:10823](../../patches/engine/01-runtime.patch#L2927) | Changed | `void VisualElement::pushVisibilityChangeTask(Runtime * runtime, bool desiredVisibility)` |

## Timer fairness

Execute replaces the pending deadline and input even when due. A Timer Messenger sets timerMessenger on scheduleMethod. After each immediate task chain runFrame activates the next consecutive due Timer Messenger before draining posts. Stop at a different event or a future deadline. A posted payload survives cancellation of the next pulse. Schedule positive delays from play time. For zero delay, scheduleMethod with nextPoll true parks the event until beginPoll inserts it in deadline order. Re-arm before sending so cancellation reaches the replacement. removeEvent searches both queues. Destruction detaches outstanding handles. Runtime::runFrame permits up to 16 passes before yielding for rendering and input. This is a fairness bound. The native player has no known limit of 16.

**Regression** - Island attic. Repeat slow and ordinary notebook restores and verify reset_pos_plat finishes before the page deletes positions. Use check-timer-poll.py for two peers and mixed callbacks. Check Album’s fly and World Broke’s cows in timer-poll.md.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [modifiers.cpp:2093](../../patches/engine/03-modifiers-and-saves.patch#L411) | Changed | `VThreadState TimerMessengerModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [modifiers.cpp:2146](../../patches/engine/03-modifiers-and-saves.patch#L431) | Changed | `void TimerMessengerModifier::trigger(Runtime *runtime)` |
| [runtime.h:1484](../../patches/engine/01-runtime.patch#L3408) | Added | `ScheduledEvent`<br>`bool _timerMessenger = false` |
| [runtime.h:1473](../../patches/engine/01-runtime.patch#L3400) | Added | `ScheduledEvent`<br>`bool isTimerMessenger() const` |
| [runtime.h:1494](../../patches/engine/01-runtime.patch#L3417) | Changed | `Scheduler`<br>`template<class T, void (T::*TMethodPtr)(Runtime *)> Common::SharedPtr<ScheduledEvent> scheduleMethod(uint64 scheduledTime, T* obj, bool nextPoll = false, bool timerMessenger = false)`<br>Previously `template<class T, void (T::*TMethodPtr)(Runtime *)> Common::SharedPtr<ScheduledEvent> scheduleMethod(uint64 scheduledTime, T* obj)` |
| [runtime.h:1508](../../patches/engine/01-runtime.patch#L3431) | Added | `Scheduler`<br>`void beginPoll()` |
| [runtime.h:1507](../../patches/engine/01-runtime.patch#L3430) | Added | `Scheduler`<br>`bool hasPendingPoll() const` |
| [runtime.h:1520](../../patches/engine/01-runtime.patch#L3439) | Added | `Scheduler`<br>`Common::Array<Common::SharedPtr<ScheduledEvent>> _nextPoll` |
| [runtime.cpp:4665](../../patches/engine/01-runtime.patch#L1075) | Added | `void Scheduler::beginPoll()` |
| [runtime.cpp:4702](../../patches/engine/01-runtime.patch#L1091) | Changed | `void Scheduler::removeEvent(const ScheduledEvent *evt)` |
| [runtime.cpp:4671](../../patches/engine/01-runtime.patch#L1082) | Changed | `Scheduler::~Scheduler()` |

## Project inactivity timer

Read or write project.userTimeout in 60 Hz ticks. A positive value arms a repeating timer. Zero disables it. A write or queued player input restarts the interval. After the deadline send User Timeout (1801,0) from the project to the shared scene and then the main scene. Dispatch waits through scene transitions. Scene scripts choose the prompt, change the interval and disable listeners.

**Regression** - Maisy's Playhouse. See [Painting Choice](../maisy.md#painting-choice-idle-prompts). Wait five seconds for a hint, then eight for another. Move the pointer during a new countdown and verify the delay restarts.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:8614](../../patches/engine/01-runtime.patch#L2228) | Added | `void Project::checkUserTimeout()` |
| [runtime.cpp:8634](../../patches/engine/01-runtime.patch#L2248) | Added | `bool Project::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| [runtime.cpp:8610](../../patches/engine/01-runtime.patch#L2224) | Added | `void Project::resetUserTimeout()` |
| [runtime.cpp:8642](../../patches/engine/01-runtime.patch#L2256) | Added | `MiniscriptInstructionOutcome Project::scriptSetUserTimeout(MiniscriptThread *thread, const DynamicValue &value)` |
| [runtime.cpp:8651](../../patches/engine/01-runtime.patch#L2266) | Changed | `MiniscriptInstructionOutcome Project::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| [runtime.cpp:7367](../../patches/engine/01-runtime.patch#L1961) | Changed | `void Runtime::queueOSEvent(const Common::SharedPtr<OSEvent> &osEvent)` |
| [runtime.h:2727](../../patches/engine/01-runtime.patch#L3692) | Added | `Project`<br>`uint32 _lastInputTick = 0` |
| [runtime.h:2726](../../patches/engine/01-runtime.patch#L3691) | Added | `Project`<br>`int32 _userTimeout = 0` |
| [runtime.h:2551](../../patches/engine/01-runtime.patch#L3630) | Added | `Project`<br>`void checkUserTimeout()` |
| [runtime.h:2549](../../patches/engine/01-runtime.patch#L3628) | Added | `Project`<br>`bool readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib) override` |
| [runtime.h:2550](../../patches/engine/01-runtime.patch#L3629) | Added | `Project`<br>`void resetUserTimeout()` |
| [runtime.h:2725](../../patches/engine/01-runtime.patch#L3690) | Added | `Project`<br>`MiniscriptInstructionOutcome scriptSetUserTimeout(MiniscriptThread *thread, const DynamicValue &value)` |

## Messenger variables and incoming data

A Windows Messenger [remembers its first successful immediate lookup](../remembering-a-variable.md) per send specification. deferMessengerVariable queues an unbound ID and name. resolveMessengerVariable searches current parents by ID and then by name on a miss. From 1.1.2 a conflicting name can override the ID. setMessengerVariable records the result as a 1c reference. Only immediate delivery writes the weak pointer and corrected ID back. A post resolves its own copy. Initialization across active scenes and clone remapping clear the pointer and keep the ID. A first miss can retry. After a successful binding, compare weak ownership to distinguish [a deleted recipient](../queued-kill.md) from an empty slot. An expired target cannot receive writes or redirect them to a namesake before reset. The result passes through [With Incoming Data](../message-relays.md). ObjectReference::isMessengerVariable records tag 1c independently of object identity. writeIncomingValue implements Set and [Get Attribute](../sending-messages.md#a-click-that-became-a-drag) destination semantics. Write through 1c, replace a 19 payload in this message. MiniScript PushGlobal converts either tag to a script object and assignment to a variable writes its value.

**Regression** - Run the [compiled lifetime test](../../tools/check-messenger-binding.py) and trigger the same Query twice in Cache and Move. Check Relay with each hop delayed, change a variable name while waiting, compare Set with script assignment, and click and drag an inventory item in World Broke.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.h:1165](../../patches/engine/01-runtime.patch#L3354) | Added | `MessengerSendSpec`<br>`mutable Common::WeakPtr<RuntimeObject> _boundVariable` |
| [runtime.h:1166](../../patches/engine/01-runtime.patch#L3355) | Added | `MessengerSendSpec`<br>`mutable uint32 _boundGUID = 0` |
| [runtime.h:2159](../../patches/engine/01-runtime.patch#L3541) | Added | `MessageProperties`<br>`void deferMessengerVariable(uint32 guid, const Common::String &name)` |
| [runtime.cpp:3155](../../patches/engine/01-runtime.patch#L521) | Added | `void MessageProperties::setMessengerVariable(const Common::WeakPtr<RuntimeObject> &variable)` |
| [runtime.cpp:3162](../../patches/engine/01-runtime.patch#L528) | Added | `void MessageProperties::resolveMessengerVariable(RuntimeVersion version)` |
| [runtime.h:2172](../../patches/engine/01-runtime.patch#L3554) | Added | `IStructuralReferenceVisitor`<br>`virtual void visitMessengerBinding(Common::WeakPtr<RuntimeObject> &variable)` |
| [runtime.cpp:351](../../patches/engine/01-runtime.patch#L56) | Added | `class MessengerBindingReset : public IStructuralReferenceVisitor` |
| [runtime.cpp:353](../../patches/engine/01-runtime.patch#L58) | Added | `MessengerBindingReset`<br>`void visitMessengerBinding(Common::WeakPtr<RuntimeObject> &variable) override` |
| [runtime.cpp:354](../../patches/engine/01-runtime.patch#L59) | Added | `MessengerBindingReset`<br>`void visitChildStructuralRef(Common::SharedPtr<Structural> &structural) override` |
| [runtime.cpp:376](../../patches/engine/01-runtime.patch#L96) | Added | `void MessengerBindingReset::visitChildStructuralRef(Common::SharedPtr<Structural> &structural)` |
| [runtime.cpp:355](../../patches/engine/01-runtime.patch#L60) | Added | `MessengerBindingReset`<br>`void visitChildModifierRef(Common::SharedPtr<Modifier> &modifier) override` |
| [runtime.cpp:381](../../patches/engine/01-runtime.patch#L101) | Added | `void MessengerBindingReset::visitChildModifierRef(Common::SharedPtr<Modifier> &modifier)` |
| [runtime.cpp:357](../../patches/engine/01-runtime.patch#L62) | Added | `MessengerBindingReset`<br>`void visitWeakModifierRef(Common::WeakPtr<Modifier> &) override` |
| [runtime.cpp:356](../../patches/engine/01-runtime.patch#L61) | Added | `MessengerBindingReset`<br>`void visitWeakStructuralRef(Common::WeakPtr<Structural> &) override` |
| [runtime.cpp:3176](../../patches/engine/01-runtime.patch#L542) | Added | `void MessageProperties::writeIncomingValue(MiniscriptThread *thread, const DynamicValue &value)` |
| [runtime.h:435](../../patches/engine/01-runtime.patch#L3292) | Added | `ObjectReference`<br>`bool isMessengerVariable = false` |
| [runtime.h:2165](../../patches/engine/01-runtime.patch#L3547) | Added | `MessageProperties`<br>`Common::ScopedPtr<VarReference> _pendingVariable` |
| [runtime.h:2158](../../patches/engine/01-runtime.patch#L3540) | Added | `MessageProperties`<br>`void setMessengerVariable(const Common::WeakPtr<RuntimeObject> &variable)` |
| [runtime.h:2160](../../patches/engine/01-runtime.patch#L3542) | Added | `MessageProperties`<br>`void resolveMessengerVariable(RuntimeVersion version)` |
| [runtime.h:2161](../../patches/engine/01-runtime.patch#L3543) | Added | `MessageProperties`<br>`void writeIncomingValue(MiniscriptThread *thread, const DynamicValue &value)` |
| [miniscript.cpp:2221](../../patches/engine/02-script-and-data.patch#L918) | Changed | `MiniscriptInstructions`<br>`MiniscriptInstructionOutcome PushGlobal::execute(MiniscriptThread *thread) const` |

## Windows Set assignments

SetModifier::consumeMessage resolves a variable source by name at delivery, reads it with varGetValue and looks up the destination separately. Set reads an incoming variable through varGetValue. A 1c destination writes through the variable while other incoming destinations pass a replacement to subsequent listeners. Windows completes a failed lookup or rejected write without a redraw. Zero requests name-only lookup in VarReference::resolveSingleModifier. VarReference::resolve stops at a detached parent. Retain link diagnostics and non-Windows prelinking. See [MiniScript locals](#binding-copied-locals) for the separate script path. See [object and variable controls](../message-relays.md).

**Regression** - [Feed and Airfield](../reading-set.md) and [Order111](../set-and-masks.md#set). Change the source between assignments and test stale names and IDs on both ends. Keep Hide listeners together when v_totem is absent.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [modifiers.cpp:592](../../patches/engine/03-modifiers-and-saves.patch#L128) | Changed | `VThreadState SetModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [runtime.cpp:2653](../../patches/engine/01-runtime.patch#L396) | Changed | `bool VarReference::resolve(Modifier *modifierScope, Common::WeakPtr<RuntimeObject> &outObject) const` |
| [runtime.cpp:2702](../../patches/engine/01-runtime.patch#L414) | Changed | `bool VarReference::resolveSingleModifier(Modifier *modifier, Common::WeakPtr<RuntimeObject> &outObject) const` |

## Script sends and destination

Resolve [Element destination 201](../owner-and-cursor.md#element-destination) to the nearest structural owner of a Windows 1.x modifier. An owner can be a subsection. Other versions retain the element filter. A script send may fix the payload or queue an extra author message based on sender, destination, scene and event. For immediate Messenger sends in Island Gallery D only, schedule the missing list replies 255 and 254 behind requests 65 and 58 on the virtual thread. The shared save still performs the writes.

**Regression** - World Broke CR01NN, PodRoom and BM03WWPush. Check one timer delivery, ambient playback and control recovery after return. In Island confirm both list completions, save and reopen D.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:2509](../../patches/engine/01-runtime.patch#L333) | Changed | `void MessengerSendSpec::sendFromMessengerWithCustomData(Runtime *runtime, Modifier *sender, RuntimeObject *triggerSource, const DynamicValue &data, RuntimeObject *customDestination) const` |
| [runtime.cpp:2371](../../patches/engine/01-runtime.patch#L317) | Changed | `void MessengerSendSpec::resolveDestination(Runtime *runtime, Modifier *sender, RuntimeObject *triggerSource, Common::WeakPtr<Structural> &outStructuralDest, Common::WeakPtr<Modifier> &outModifierDest, RuntimeObject *customDestination) const` |
| [miniscript.cpp:875](../../patches/engine/02-script-and-data.patch#L613) | Changed | `MiniscriptInstructions`<br>`MiniscriptInstructionOutcome Send::execute(MiniscriptThread *thread) const` |
| [hacks.h:65](../../patches/engine/07-game-quirks.patch#L251) | Added | `GameQuirks`<br>`void (*fixMessage)(uint32 sender, uint32 target, const Event &, DynamicValue &) = nullptr` |
| [hacks.h:67](../../patches/engine/07-game-quirks.patch#L253) | Added | `GameQuirks`<br>`uint32 (*extraMessage)(uint32 sender, uint32 target, const Event &, const Structural *) = nullptr` |

## Failed If Messenger conditions

When a condition failed during execution, treat it as a non-send and continue the surrounding message dispatch. The return value of evaluateTruthOfResult indicates whether dispatch can proceed. The output parameter is false. Do not coerce a partial stack to a successful condition. Preserve the original script warning and the normal checks for a successfully completed expression.

**Regression** - [Island attic](../keyboard-dispatch.md#an-unfinished-condition). Restore the Cabin with the key while grenier1 is current. On a missing num_page, 2D2F1 must not emit 900/3099. Verify subsequent object clones and toolbar release. Test a successful If Messenger separately.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [miniscript.cpp:2464](../../patches/engine/02-script-and-data.patch#L973) | Changed | `bool MiniscriptThread::evaluateTruthOfResult(bool &isTrue)` |

## Write through a message or list

Forward a field or indexed write on incoming to the live object carried by the message. Continue a chained assignment when the parent is already a writable proxy. Propagate failures from a list member and reject expired references. Compound assignment copies matching variable fields by name, recursively, using Set semantics for object references. A failed copy can leave earlier fields written.

**Regression** - Maisy's Playhouse. Check [layer rotation](../maisy.md#who-catches-the-click) and [registration](../maisy.md#sets-and-lists).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [miniscript.cpp:1850](../../patches/engine/02-script-and-data.patch#L824) | Changed | `MiniscriptInstructions`<br>`MiniscriptInstructionOutcome GetChild::execute(MiniscriptThread *thread) const` |
| [miniscript.cpp:827](../../patches/engine/02-script-and-data.patch#L592) | Changed | `MiniscriptInstructions`<br>`MiniscriptInstructionOutcome Set::execute(MiniscriptThread *thread) const` |
| [miniscript.cpp:795](../../patches/engine/02-script-and-data.patch#L544) | Added | `MiniscriptInstructions`<br>`static bool copyCompoundValue(Modifier *target, Modifier *source)` |
| [miniscript.cpp:2504](../../patches/engine/02-script-and-data.patch#L990) | Changed | `MiniscriptInstructionOutcome MiniscriptThread::IncomingDataWriteInterface::refAttrib(MiniscriptThread *thread, DynamicValueWriteProxy &proxy, void *objectRef, uintptr ptrOrOffset, const Common::String &attrib)` |
| [miniscript.cpp:2514](../../patches/engine/02-script-and-data.patch#L1002) | Changed | `MiniscriptInstructionOutcome MiniscriptThread::IncomingDataWriteInterface::refAttribIndexed(MiniscriptThread *thread, DynamicValueWriteProxy &proxy, void *objectRef, uintptr ptrOrOffset, const Common::String &attrib, const DynamicValue &index)` |
| [runtime.cpp:1247](../../patches/engine/01-runtime.patch#L172) | Changed | `MiniscriptInstructionOutcome DynamicList::WriteProxyInterface::refAttribIndexed(MiniscriptThread *thread, DynamicValueWriteProxy &proxy, void *objectRef, uintptr ptrOrOffset, const Common::String &attrib, const DynamicValue &index)` |

## Binding copied locals

[PushValue](scripting.md#rectangle-values-and-spatial-literals) calls getRefByIndex for each local operand (1f9). Windows modifier locals use the current sender’s scope on every push. Keep the repaired ID in this instance’s local table. Discard the pointer after use. The [two-name control](../remembering-a-variable.md) shows why. VarReference::resolveLocal checks ID first, then searches current parents by name on a miss. From 1.1.2 a name mismatch also triggers that search. Keep the ID hit if no name fits. Global references and structural matches keep their old path. Album retains the same-name sound-effect modifier. [The card returns to its initial hidden state](../retail-binding.md#the-ball) on the scene move. No title policy participates in binding. See the [original player trace](../player-binding.md).

**Regression** - Album ball expansion after restoring Frog, Voyage frog restart and World Broke garden. On expansion require Parent Changed and no extra Hide from the local. Return the ball to the margin and reload.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:4480](../../patches/engine/01-runtime.patch#L1044) | Added | `Common::WeakPtr<RuntimeObject> ObjectLinkingScope::resolveLocal(uint32 guid, const Common::String &name) const` |
| [runtime.h:1340](../../patches/engine/01-runtime.patch#L3364) | Added | `ObjectLinkingScope`<br>`Common::WeakPtr<RuntimeObject> resolveLocal(uint32 guid, const Common::String &name) const` |
| [miniscript.cpp:93](../../patches/engine/02-script-and-data.patch#L241) | Changed | `void MiniscriptReferences::linkInternalReferences(ObjectLinkingScope *scope)` |
| [miniscript.cpp:135](../../patches/engine/02-script-and-data.patch#L250) | Changed | `Common::WeakPtr<RuntimeObject> MiniscriptReferences::getRefByIndex(uint index, MiniscriptThread *thread)`<br>Previously `Common::WeakPtr<RuntimeObject> MiniscriptReferences::getRefByIndex(uint index) const` |
| [miniscript.h:72](../../patches/engine/02-script-and-data.patch#L1019) | Changed | `MiniscriptReferences`<br>`Common::WeakPtr<RuntimeObject> getRefByIndex(uint index, MiniscriptThread *thread)`<br>Previously `Common::WeakPtr<RuntimeObject> getRefByIndex(uint index) const` |
| [runtime.cpp:2628](../../patches/engine/01-runtime.patch#L374) | Added | `Common::WeakPtr<RuntimeObject> VarReference::resolveLocal(Modifier *sender, uint32 id, const Common::String &name, RuntimeVersion version)` |
| [runtime.h:403](../../patches/engine/01-runtime.patch#L3281) | Added | `VarReference`<br>`static Common::WeakPtr<RuntimeObject> resolveLocal(Modifier *sender, uint32 id, const Common::String &name, RuntimeVersion version)` |

## Reading a variable through .object

For non-indexed MiniScript rvalues, preserve specialized object readers (including ObjRefP and Bitmap). If the object has no such getter, Windows 1.x variables supply their typed value for the exact attribute object. A path remains a string. See the [BASIC dispatch](../variable-object.md). Other failed names still stop the instruction.

**Regression** - Album and Voyage placer_photo0. Verify fresh prints and check plain text, a misspelled attribute and a reference separately.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [miniscript.cpp:1958](../../patches/engine/02-script-and-data.patch#L835) | Changed | `MiniscriptInstructions`<br>`MiniscriptInstructionOutcome GetChild::readRValueAttrib(MiniscriptThread *thread, DynamicValue &valueSrcDest, const Common::String &attrib) const` |

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)
