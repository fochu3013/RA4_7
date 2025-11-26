# Árvore sintática (última execução)

```
{
  "kind": "PROGRAM",
  "value": null,
  "children": [
    {
      "kind": "BLOCK",
      "value": null,
      "children": [
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "NUM",
              "value": "0",
              "children": []
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "NUM",
              "value": "1",
              "children": []
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "A",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "BINOP",
              "value": "+",
              "children": [
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "A",
                      "children": []
                    }
                  ]
                },
                {
                  "kind": "MEMLOAD",
                  "value": null,
                  "children": [
                    {
                      "kind": "MEM",
                      "value": "B",
                      "children": []
                    }
                  ]
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "T",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "A",
              "children": []
            }
          ]
        },
        {
          "kind": "MEMSTORE",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "T",
                  "children": []
                }
              ]
            },
            {
              "kind": "MEM",
              "value": "B",
              "children": []
            }
          ]
        },
        {
          "kind": "RES",
          "value": null,
          "children": [
            {
              "kind": "MEMLOAD",
              "value": null,
              "children": [
                {
                  "kind": "MEM",
                  "value": "B",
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
