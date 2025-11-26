# Árvore atribuída (última execução)

Fonte: tests/fibonacci.txt

```
{
  "kind": "PROGRAM",
  "value": null,
  "type": "unit",
  "children": [
    {
      "kind": "BLOCK",
      "value": null,
      "type": "unit",
      "children": [
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "NUM",
              "value": "0",
              "type": "int",
              "children": []
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "NUM",
              "value": "1",
              "type": "int",
              "children": []
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "A",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "type": "int",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "type": null,
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "type": "int",
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "type": null,
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "type": null,
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "type": null,
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "type": "unit",
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "type": "int",
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "type": null,
                  "children": []
                }
              ]
            }
          ]
        }
      ]
    }
  ]
}
```
