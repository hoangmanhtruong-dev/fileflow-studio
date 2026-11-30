namespace BFR.App.UiTests;

using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using Microsoft.Diagnostics.Runtime;

/// <summary>TẠM THỜI (nhánh diag): chụp snapshot tiến trình bằng ClrMD và in đường GC root giữ một đối tượng.</summary>
internal static class LeakDiag
{
    public static string Explain(string typeName, int maxTargets = 2)
    {
        var sb = new StringBuilder();
        try
        {
            using var dt = DataTarget.CreateSnapshotAndAttach(Environment.ProcessId);
            using var runtime = dt.ClrVersions[0].CreateRuntime();
            var heap = runtime.Heap;

            var targets = heap.EnumerateObjects()
                .Where(o => o.Type?.Name == typeName)
                .Select(o => o.Address)
                .ToHashSet();
            sb.AppendLine($"[LeakDiag] {targets.Count} live {typeName} in snapshot");
            if (targets.Count == 0) return sb.ToString();

            var parent = new Dictionary<ulong, ulong>();
            var rootOf = new Dictionary<ulong, string>();
            var queue = new Queue<ulong>();
            foreach (var root in heap.EnumerateRoots())
            {
                var addr = root.Object.Address;
                if (addr == 0 || rootOf.ContainsKey(addr)) continue;
                rootOf[addr] = $"{root.RootKind} @{root.Address:x}";
                parent[addr] = 0;
                queue.Enqueue(addr);
            }

            var found = new List<ulong>();
            while (queue.Count > 0 && found.Count < maxTargets)
            {
                var cur = queue.Dequeue();
                if (targets.Contains(cur)) { found.Add(cur); continue; }
                var obj = heap.GetObject(cur);
                if (!obj.IsValid) continue;
                foreach (var child in obj.EnumerateReferences(carefully: true, considerDependantHandles: true))
                {
                    if (child.Address == 0 || parent.ContainsKey(child.Address)) continue;
                    parent[child.Address] = cur;
                    queue.Enqueue(child.Address);
                }
            }

            if (found.Count == 0) sb.AppendLine("[LeakDiag] targets not reachable from strong roots (only weak/finalizable)");
            foreach (var t in found)
            {
                var chain = new List<ulong>();
                for (var a = t; a != 0; a = parent[a]) chain.Add(a);
                chain.Reverse();
                sb.AppendLine($"[LeakDiag] path to {t:x} (root {rootOf[chain[0]]}):");
                foreach (var a in chain)
                    sb.AppendLine($"    {a:x} {heap.GetObjectType(a)?.Name}");
            }
        }
        catch (Exception ex)
        {
            sb.AppendLine("[LeakDiag] failed: " + ex);
        }
        var text = sb.ToString();
        Console.WriteLine(text);
        return text;
    }
}
