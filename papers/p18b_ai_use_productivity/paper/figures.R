# P18b paper figures (v2 wording) (presentation only; house style, docs/figure_style.md).
# Reads the tidy files written by fig_data.py from committed look-1 outputs; no estimation.
# Usage (repo root, with an R library holding ggplot2 4.x, ragg, patchwork):
#   Rscript papers/p18b_ai_use_productivity/paper/figures.R
source("R/figures/theme_ailabor.R")
suppressPackageStartupMessages({ library(ggplot2) })
base <- "papers/p18b_ai_use_productivity/paper/figures"
inp <- file.path(base, "data")
mlab <- function(v) gsub("-", "\u2212", sprintf("%+.2f", v), fixed = TRUE)
blue <- AIL_OKABE_ITO[["blue"]]; verm <- AIL_OKABE_ITO[["vermillion"]]

# F1. Event study paths, both exposures, 12-sector bands ----------------------------------
ES <- read.csv(file.path(inp, "event_study.csv"))
names(ES) <- sub("_0_95$", "_0.95", sub("_0_9$", "_0.9", names(ES)))
ES$exposure <- factor(ES$exposure, levels = c("Task exposure (Eloundou et al.)",
                                              "Reported AI time savings (RPS)"))
f1 <- function(mode) {
  m <- ail_mode(mode)
  band <- ail_mix(ail_col(blue, mode), m$paper, if (mode == "dark") 0.22 else 0.14)
  ggplot() +
    geom_ribbon(data = ES, aes(x = year, ymin = sup_lo, ymax = sup_hi), fill = band, colour = NA) +
    geom_hline(yintercept = 0, colour = ail_mix(m$ink, m$paper, 0.5), linewidth = 0.3) +
    geom_vline(xintercept = 2022.5, colour = ail_mix(m$ink, m$paper, 0.35), linewidth = 0.3,
               linetype = "dashed") +
    ail_pointintervals(ES[ES$year != 2022, ], blue, mode, x = "year", estimate = "est",
                       levels = c(0.9, 0.95)) +
    geom_point(data = ES[ES$year == 2022, ], aes(x = year, y = est), shape = 4, size = 1.6,
               colour = ail_mix(m$ink, m$paper, 0.6)) +
    facet_wrap(~exposure, ncol = 2) +
    scale_x_continuous(breaks = seq(2015, 2025, 2)) +
    labs(title = "Output per hour in more vs less AI-exposed industries, relative to 2022",
         x = NULL, y = "Gap, 75th vs 25th percentile industry (%)",
         caption = paste0("151 BLS four-digit industries, 2019 employment weights. Points: coefficients; thick and thin bars: pointwise 90% and 95%\n",
                          "intervals; shaded: simultaneous (sup-t) 90% band over all ten years. 12-sector wild cluster bootstrap-t (Webb weights,\n",
                          "B = 9,999). Reference year 2022 (cross). Exploratory, not pre-registered.")) +
    theme_ailabor(mode) + theme(panel.spacing = unit(12, "pt"))
}

# F2. Contributions to the fixed-weight acceleration --------------------------------------
C <- read.csv(file.path(inp, "contributions.csv"))
C$ai_producer <- C$ai_producer == "True"
C <- C[order(-C$contribution), ]
top <- head(C, 8); bot <- tail(C, 6)
mid <- C[!(C$line %in% c(top$line, bot$line)), ]
other <- data.frame(line = NA, industry = "other", short = sprintf("Other %d industries", nrow(mid)),
                    ai_producer = FALSE, acc = NA, out_share = sum(mid$out_share),
                    contribution = sum(mid$contribution))
prodC <- C[C$ai_producer, ]
D <- rbind(top[, names(other)], other, bot[, names(other)])
D$kind <- ifelse(D$ai_producer, "AI-producing industry", ifelse(is.na(D$line), "Other", "Other industry"))
D$short <- factor(D$short, levels = rev(D$short))
tot <- sum(C$contribution); prod <- sum(prodC$contribution)
f2 <- function(mode) {
  m <- ail_mode(mode)
  cols <- c("AI-producing industry" = ail_col(verm, mode), "Other industry" = ail_col(blue, mode),
            "Other" = ail_mix(m$ink, m$paper, 0.45))
  ggplot(D, aes(y = short, x = contribution, fill = kind)) +
    geom_vline(xintercept = 0, colour = ail_mix(m$ink, m$paper, 0.5), linewidth = 0.3) +
    geom_col(width = 0.7) +
    geom_text(aes(label = mlab(contribution),
                  hjust = ifelse(contribution >= 0, -0.15, 1.15)),
              size = 8, size.unit = "pt", family = ail_font(), colour = m$ink) +
    scale_fill_manual(values = cols, breaks = c("AI-producing industry", "Other industry")) +
    scale_x_continuous(limits = c(-0.25, 0.36), breaks = seq(-0.2, 0.3, 0.1)) +
    labs(title = "Which industries carried the 2023–25 productivity acceleration",
         subtitle = sprintf("Fixed 2019 output weights, 57 industries: total %s pp/yr; four AI-supplying industries %s; gains and losses in the other 53 largely offset",
                            mlab(tot), mlab(prod)),
         x = "Contribution = 2019 output share × acceleration (pp per year)", y = NULL,
         caption = paste0("Acceleration: mean annual growth of real value added per job, 2023–25 minus 2014–19 (BEA, QCEW). AI producers: computer\n",
                          "and electronic products (−0.02, not shown), publishing incl. software, data processing and hosting, computer systems design.\n",
                          "Industry membership, not AI revenue. Exploratory, descriptive.")) +
    theme_ailabor(mode) + theme(legend.position = "top", legend.justification = "left",
                                legend.title = element_blank(), panel.grid.major.y = element_blank())
}

# F3. Decomposition bridge (waterfall) ----------------------------------------------------
B <- read.csv(file.path(inp, "bridge.csv"))
B$end <- NA; B$start <- NA; run <- 0
for (i in seq_len(nrow(B))) {
  if (B$kind[i] == "start") { B$start[i] <- 0; B$end[i] <- B$value[i]; run <- B$value[i] }
  else if (B$kind[i] == "total") { B$start[i] <- 0; B$end[i] <- B$value[i]; run <- B$value[i] }
  else { B$start[i] <- run; B$end[i] <- run + B$value[i]; run <- run + B$value[i] }
}
B$label <- factor(B$label, levels = B$label)
B$type <- ifelse(B$kind == "step", ifelse(B$value >= 0, "up", "down"), "level")
f3 <- function(mode) {
  m <- ail_mode(mode)
  cols <- c(up = ail_col(blue, mode), down = ail_col(verm, mode), level = ail_mix(m$ink, m$paper, 0.55))
  ggplot(B) +
    geom_hline(yintercept = 0, colour = ail_mix(m$ink, m$paper, 0.5), linewidth = 0.3) +
    geom_rect(aes(xmin = as.numeric(label) - 0.36, xmax = as.numeric(label) + 0.36,
                  ymin = pmin(start, end), ymax = pmax(start, end), fill = type)) +
    geom_text(aes(x = as.numeric(label), y = pmax(start, end) + 0.025,
                  label = mlab(value)),
              size = 8, size.unit = "pt", family = ail_font(), colour = m$ink, vjust = 0) +
    scale_fill_manual(values = cols, guide = "none") +
    scale_x_continuous(breaks = seq_len(nrow(B)), labels = stringr_wrap(levels(B$label))) +
    scale_y_continuous(limits = c(-0.3, 0.62), breaks = seq(-0.2, 0.6, 0.2)) +
    labs(title = "From job-weighted to chained: an exact bridge for 57 matched industries",
         x = NULL, y = "Acceleration, 2023–25 vs 2014–19 (pp per year)",
         caption = paste0("Grey bars are aggregates; colored bars are the terms that move one into the next. Level premia: (output share −\n",
                          "job share) × acceleration. The national BLS break is +1.40 pp/yr and BEA private GDP per job +0.86 (different\n",
                          "universes and weights). Exploratory, descriptive.")) +
    theme_ailabor(mode) + theme(panel.grid.major.x = element_blank())
}
stringr_wrap <- function(x, width = 16) vapply(x, function(s) paste(strwrap(s, width), collapse = "\n"), "")

ail_save(f1, "p18b_f1_event_study", base, height = 3.9)
ail_save(f2, "p18b_f2_contributions", base, height = 4.4)
ail_save(f3, "p18b_f3_bridge", base, height = 3.9)
cat("figures written\n")
