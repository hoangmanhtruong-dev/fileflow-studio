namespace BFR.Documents.Tests;

using BFR.Documents.Ocr;
using Xunit;

public sealed class OcrLayoutTests
{
    private static OcrLineBox MakeLine(string text, double x, double y, double width, double height)
    {
        var parts = text.Split(' ', StringSplitOptions.RemoveEmptyEntries);
        var words = new List<OcrWordBox>(parts.Length);
        var wordWidth = parts.Length > 0 ? Math.Max(8, (width - (parts.Length - 1) * 6) / parts.Length) : width;
        var curX = x;
        foreach (var p in parts)
        {
            words.Add(new OcrWordBox(p, curX, y, wordWidth, height));
            curX += wordWidth + 6;
        }

        return new OcrLineBox(text, x, y, width, height, words);
    }

    // ── OcrLayoutFormatter ───────────────────────────────────────────────────

    [Fact]
    public void FormatPagesToMarkdown_DetectsHeadingsByRelativeHeight()
    {
        var page = new OcrPageLayout(1, 1000, 1400, new[]
        {
            MakeLine("Annual Financial Report", 80, 60, 420, 34),  // 1.7x median -> #
            MakeLine("Executive Summary", 80, 130, 300, 27),       // 1.35x median -> ##
            MakeLine("Revenue increased significantly across all regions this fiscal year.", 80, 190, 760, 20),
            MakeLine("Operating margins remained strong due to disciplined cost control.", 80, 218, 760, 20),
            MakeLine("Cash flow from operations reached a new record high.", 80, 246, 680, 20)
        });

        var md = OcrLayoutFormatter.FormatPagesToMarkdown(new[] { page });

        Assert.Contains("# Annual Financial Report", md);
        Assert.Contains("## Executive Summary", md);
        Assert.Contains("Revenue increased significantly across all regions this fiscal year.", md);
    }

    [Fact]
    public void FormatPagesToMarkdown_DetectsAlignedMultiColumnTable()
    {
        var page = new OcrPageLayout(1, 1000, 1400, new[]
        {
            MakeLine("Quarter", 80, 100, 120, 18),
            MakeLine("Revenue", 380, 100, 120, 18),
            MakeLine("Growth", 680, 100, 100, 18),

            MakeLine("Q1 2026", 80, 132, 120, 18),
            MakeLine("$1.2M", 380, 132, 100, 18),
            MakeLine("+12%", 680, 132, 80, 18),

            MakeLine("Q2 2026", 80, 164, 120, 18),
            MakeLine("$1.5M", 380, 164, 100, 18),
            MakeLine("+25%", 680, 164, 80, 18)
        });

        var md = OcrLayoutFormatter.FormatPagesToMarkdown(new[] { page });

        Assert.Contains("| Quarter | Revenue | Growth |", md);
        Assert.Contains("| --- | --- | --- |", md);
        Assert.Contains("| Q1 2026 | $1.2M | +12% |", md);
        Assert.Contains("| Q2 2026 | $1.5M | +25% |", md);
    }

    [Fact]
    public void FormatPagesToMarkdown_DetectsSingleLineWideGapTable()
    {
        var row1 = new OcrLineBox("Item Price", 80, 100, 500, 18, new[]
        {
            new OcrWordBox("Item", 80, 100, 60, 18),
            new OcrWordBox("Price", 420, 100, 70, 18)
        });
        var row2 = new OcrLineBox("Widget $10", 80, 130, 500, 18, new[]
        {
            new OcrWordBox("Widget", 80, 130, 80, 18),
            new OcrWordBox("$10", 420, 130, 50, 18)
        });

        var page = new OcrPageLayout(1, 1000, 1400, new[] { row1, row2 });
        var md = OcrLayoutFormatter.FormatPagesToMarkdown(new[] { page });

        Assert.Contains("| Item | Price |", md);
        Assert.Contains("| --- | --- |", md);
        Assert.Contains("| Widget | $10 |", md);
    }

    [Fact]
    public void FormatPagesToMarkdown_MergesParagraphSplitAcrossPages()
    {
        var page1 = new OcrPageLayout(1, 1000, 1400, new[]
        {
            MakeLine("This sentence begins on the first page and continues without", 80, 1200, 760, 20)
        });
        var page2 = new OcrPageLayout(2, 1000, 1400, new[]
        {
            MakeLine("any terminal punctuation onto the second page seamlessly.", 80, 100, 760, 20)
        });

        var md = OcrLayoutFormatter.FormatPagesToMarkdown(new[] { page1, page2 });

        Assert.Equal(
            "This sentence begins on the first page and continues without any terminal punctuation onto the second page seamlessly.",
            md);
    }

    [Fact]
    public void FormatPagesToMarkdown_DoesNotMergeWhenPreviousPageEndsWithPeriod()
    {
        var page1 = new OcrPageLayout(1, 1000, 1400, new[]
        {
            MakeLine("First paragraph ends cleanly with a period.", 80, 1200, 700, 20)
        });
        var page2 = new OcrPageLayout(2, 1000, 1400, new[]
        {
            MakeLine("Second paragraph starts on page two.", 80, 100, 640, 20)
        });

        var md = OcrLayoutFormatter.FormatPagesToMarkdown(new[] { page1, page2 });

        Assert.Contains("First paragraph ends cleanly with a period.\n\nSecond paragraph starts on page two.", md);
    }

    [Fact]
    public void FormatPagesToMarkdown_EmptyInput_ReturnsEmptyString()
    {
        Assert.Equal(string.Empty, OcrLayoutFormatter.FormatPagesToMarkdown(Array.Empty<OcrPageLayout>()));
    }
}
