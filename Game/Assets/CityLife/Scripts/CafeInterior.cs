using UnityEngine;

/// <summary>
/// 根据主角脚下的位置切换建筑的室内外视图。
/// </summary>
[DisallowMultipleComponent]
public sealed class CafeInterior : MonoBehaviour
{
    // 建筑外观覆盖层；主角进入室内时关闭。
    [SerializeField] private SpriteRenderer exterior;
    // 室内判定区域；用触发器覆盖可进入的地面与门槛。
    [SerializeField] private BoxCollider2D interiorBounds;
    // 主角 Transform，以脚下接地点作为判定点，留空时按场景查找。
    [SerializeField] private Transform player;
    // 可选的室内物体组，用于避免轮廓不同的室内底图和家具从外观边缘露出。
    [SerializeField] private GameObject interior;

    private void Start()
    {
        if (player != null)
            return;

        // 预制体放入场景时可沿用该场景中唯一的主角。
        PlayerMovement scenePlayer = null;
        var scene = gameObject.scene;
        foreach (PlayerMovement candidate in FindObjectsByType<PlayerMovement>())
        {
            if (candidate.gameObject.scene != scene)
                continue;

            // 场景中有多名主角时，由 Inspector 明确指定判定对象。
            if (scenePlayer != null)
                return;

            scenePlayer = candidate;
        }

        if (scenePlayer != null)
            player = scenePlayer.transform;
    }

    private void LateUpdate()
    {
        if (exterior == null || interiorBounds == null || player == null)
            return;

        // 在本帧移动完成后切换画面，独立于室内物体组的墙体始终参与碰撞。
        bool isInside = interiorBounds.OverlapPoint(player.position);
        exterior.enabled = !isInside;
        if (interior != null && interior.activeSelf != isInside)
            interior.SetActive(isInside);
    }
}
