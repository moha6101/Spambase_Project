# Weka Explorer experiment index

All 15 runs use the same nominal target and stratified 10-fold cross-validation with seed 1.

[Consolidated metrics and confusion matrices](results.csv) · [Method and execution log](method-log.md) · [Default-cache diagnostic runs](diagnostics/default-kernel-cache/results.csv)

| Run | Configuration | Accuracy | Spam F1 | Evidence |
| --- | --- | ---: | ---: | --- |
| E01 | ZeroR | 60.5955% | 0.000* | [output](E01-ZeroR/weka-explorer-output.txt), [metrics](E01-ZeroR/metrics.csv), [result screenshot](E01-ZeroR/screenshots/04-zeror-results-confusion-matrix.png), [setup](E01-ZeroR/README.md) |
| E02 | SMO PolyKernel, C=0.1 | 68.0070% | 0.338 | [output](E02/weka-explorer-output.txt), [metrics](E02/metrics.csv), [result screenshot](E02/screenshots/03-explorer-results.jpg), [settings](E02/classifier-settings.txt), [setup screenshot](E02/screenshots/02-explorer-setup.jpg) |
| E03 | SMO PolyKernel, C=1 | 81.5692% | 0.709 | [output](E03/weka-explorer-output.txt), [metrics](E03/metrics.csv), [result screenshot](E03/screenshots/03-explorer-results.jpg), [settings](E03/classifier-settings.txt), [setup screenshot](E03/screenshots/02-explorer-setup.jpg) |
| E04 | SMO PolyKernel, C=10 | 87.6114% | 0.822 | [output](E04/weka-explorer-output.txt), [metrics](E04/metrics.csv), [result screenshot](E04/screenshots/03-explorer-results.jpg), [settings](E04/classifier-settings.txt), [setup screenshot](E04/screenshots/02-explorer-setup.jpg) |
| E05 | SMO NormalizedPolyKernel, C=0.1 | 91.3062% | 0.886 | [output](E05/weka-explorer-output.txt), [metrics](E05/metrics.csv), [result screenshot](E05/screenshots/03-explorer-results.jpg), [settings](E05/classifier-settings.txt), [setup screenshot](E05/screenshots/02-explorer-setup.jpg) |
| E06 | SMO NormalizedPolyKernel, C=1 | 93.1102% | 0.911 | [output](E06/weka-explorer-output.txt), [metrics](E06/metrics.csv), [result screenshot](E06/screenshots/03-explorer-results.jpg), [settings](E06/classifier-settings.txt), [setup screenshot](E06/screenshots/02-explorer-setup.jpg) |
| E07 | SMO NormalizedPolyKernel, C=10 | 94.0882% | 0.925 | [output](E07/weka-explorer-output.txt), [metrics](E07/metrics.csv), [result screenshot](E07/screenshots/03-explorer-results.jpg), [settings](E07/classifier-settings.txt), [setup screenshot](E07/screenshots/02-explorer-setup.jpg) |
| E08 | SMO RBFKernel, C=0.1 | 60.5955% | 0.000* | [output](E08/weka-explorer-output.txt), [metrics](E08/metrics.csv), [result screenshot](E08/screenshots/03-explorer-results.jpg), [settings](E08/classifier-settings.txt), [setup screenshot](E08/screenshots/02-explorer-setup.jpg) |
| E09 | SMO RBFKernel, C=1 | 74.5490% | 0.545 | [output](E09/weka-explorer-output.txt), [metrics](E09/metrics.csv), [result screenshot](E09/screenshots/03-explorer-results.jpg), [settings](E09/classifier-settings.txt), [setup screenshot](E09/screenshots/02-explorer-setup.jpg) |
| E10 | SMO RBFKernel, C=10 | 87.4158% | 0.826 | [output](E10/weka-explorer-output.txt), [metrics](E10/metrics.csv), [result screenshot](E10/screenshots/03-explorer-results.jpg), [settings](E10/classifier-settings.txt), [setup screenshot](E10/screenshots/02-explorer-setup.jpg) |
| E11 | NaiveBayes, supervised discretization off | 79.2871% | 0.784 | [output](E11/weka-explorer-output.txt), [metrics](E11/metrics.csv), [result screenshot](E11/screenshots/03-explorer-results.jpg), [settings](E11/classifier-settings.txt), [setup screenshot](E11/screenshots/02-explorer-setup.jpg) |
| E12 | NaiveBayes, supervised discretization on | 89.8500% | 0.866 | [output](E12/weka-explorer-output.txt), [metrics](E12/metrics.csv), [result screenshot](E12/screenshots/03-explorer-results.jpg), [settings](E12/classifier-settings.txt), [setup screenshot](E12/screenshots/02-explorer-setup.jpg) |
| E13 | ZeroR + Discretize | 60.5955% | 0.000* | [output](E13/weka-explorer-output.txt), [metrics](E13/metrics.csv), [result screenshot](E13/screenshots/03-explorer-results.jpg), [settings](E13/classifier-settings.txt), [setup screenshot](E13/screenshots/02-explorer-setup.jpg) |
| E14 | Selected SMO + Discretize | 95.0011% | 0.936 | [output](E14/weka-explorer-output.txt), [metrics](E14/metrics.csv), [result screenshot](E14/screenshots/03-explorer-results.jpg), [settings](E14/classifier-settings.txt), [setup screenshot](E14/screenshots/02-explorer-setup.jpg) |
| E15 | Selected NaiveBayes + Discretize | 89.8500% | 0.866 | [output](E15/weka-explorer-output.txt), [metrics](E15/metrics.csv), [result screenshot](E15/screenshots/03-explorer-results.jpg), [settings](E15/classifier-settings.txt), [setup screenshot](E15/screenshots/02-explorer-setup.jpg) |

*Weka displays `?` when there are no positive predictions. The count-based spam F1 is zero in those runs.
