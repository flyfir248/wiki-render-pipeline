# Krita transform masks

Sources: Krita 5.3 manual, *Transformation Masks*, *Transform Tool*, *Animation with Krita*.

## 1. What it does
A transform mask moves, rotates, shears, scales or puts perspective on a layer or group **without changing its
pixels**. Since 5.0 transform masks can be tweened over time with the Animation Curves docker. The mask stores one
transform mode; Warp, Cage and Liquify are also available through the Transform tool (they update about every 3 s
when the source changes, affine modes update instantly).

## 2. Why it matters
It is the bridge between still painting and animation: a painted arm can rotate at the shoulder, a background plate
can drift, a sleeve can bend with a cage, all reversibly. It replaces V1's "slide the whole PNG" moves with
part-level motion on real joints.

## 3. Interface
- Add: right-click a layer or group in the Layers docker > **Add > Transform Mask** (the tutorial groups the layers first).
- Edit: select the mask, choose the **Transform tool (Ctrl+T)**, pick a mode in Tool Options, transform on canvas, press Enter / Apply. Re-editing uses the stored mode; switching modes undoes the transform.
- Toggle the mask's visibility to compare with the original.
- Transform tool modes: Free Transform (Shift keeps aspect, Ctrl skews perspective, Alt limits the pivot to the bounds), Warp (Rigid / Affine / Similitude; subdivision or drawn anchors), Perspective, Cage (closed cage, min 3 points; Preview/Real granularity), Liquify, Mesh (since 4.4.2; Mesh Size sets patches).
- Mesh shortcuts (manual): drag node; Shift+drag = unlocked move; Ctrl+Alt+drag on a border = split; Ctrl+left-click = multi-select; Shift+drag outside = move all; drag outside = rotate; Ctrl+drag outside = scale.

## 4. Tools and dockers
Layers docker, Transform tool, Animation Curves (for tweening), Timeline.

## 5. Workflow (a cut-out joint)
1. Paint the limb on its own layer with overlap at the joint (paint the shoulder ball under the sleeve).
2. Put it in a group; set the group's pivot by placing the Transform tool's rotation centre on the joint.
3. Add a transform mask to the group; add a scalar keyframe at the first frame; rotate; go forward; rotate again.
4. Shape easing in Animation Curves (Bezier).
5. For cloth or a bending paper, use Cage on the mask, with cage points along the fold.
6. Where the bend would distort the painting visibly, stop and redraw that frame instead (rule: transforms for rigid parts, drawings for changes of shape).

## 6. Shortcuts
Transform tool **Ctrl+T**, Move tool **T** (defaults, 5.3.5). Mesh/Cage modifiers as listed above (manual).

## 7. Buffett example
Exercise B: Warren lifts the stock certificate. Forearm and hand layers rotate on transform masks between drawn key
poses; the certificate gets a Cage mask so the paper bows as he raises it; the moment he grips it is a new drawing.

## 8. Common mistakes
- Rotating a limb painted without joint overlap (a gap opens at the elbow).
- Stretching faces with warp (reads as rubber).
- Switching transform mode on an existing mask (the previous transform is undone).

## 9. Exercise
A hanging sign with two chains: group, transform mask, damped swing on rotation; then a Cage-deformed awning flapping in wind on the same shot.

## 10. Quality standard
No visible seams at joints at any frame; no rubbery distortion on faces or hard objects; all moves eased.
