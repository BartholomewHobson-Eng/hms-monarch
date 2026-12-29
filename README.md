# HMS Monarch

**Designing a modular warship by introducing a deck interface for mission specific equipment.**

MEng Integrated Design Engineering final year project, University of Bath, 2023–24. Author: Bartholomew A. Hobson.

I've decided to publish my Thesis as my first activity on GitHub. HMS Monarch represents the backbone of the skills I learned while studying Integrated Design Engineering - skills which have been developed and progressed by a range of work and personal projects. By learning the basic of using Git through the uploading of my Thesis, I hope to build a repository of demonstrable skills that I may take forward in my professional and personal life as an engineer. 


HMS Monarch 

<p align = "center">
    <img src="images/HMS-Monarch-Decal.png" alt="HMS Monarch Decal" width="300">
    <br>
    <em>Figure 1: HMS Monarch Decal.
</p>

## Summary

This document presents the concept designs for HMS Monarch, a modern multi-role frigate for the Royal Navy. The vessel features standardized modular interfaces on its flight deck, allowing for the integration of mission-specific equipment in the form of containerised modules. These modules enhance the vessel’s versatility in various operational scenarios.

The design journey documented here outlines the development of HMS Monarch and its innovative Mark IV module interface. The final design of the frigate measures 113.4 meters, weighs 2,984 tonnes, and is estimated at £156 million. The interface enables the integration and removal of complete systems on the aft flight deck, with minimal internal space impact and a slight performance trade-off. The project commenced with the comprehensive design of the vessel, including power, radar, and weapon systems. This was used to provide vital environmental and simulation data for the module interface. Modelling here was used to test the interface designs against a set of pass / fail criteria. Subsequently, the Mark IV module interface was developed using the TRIZ methodology, culminating in a stable design suitable for accommodating complex systems such as towed sonar arrays or torpedo launchers.

Key features of the Mark IV interface include high stability for integrated modules and seamless operation with an onboard Wildcat helicopter when modules are not present. The project achieved 91% of essential specifications and 68% of all specifications detailed during previous research.

## The question

How can I introduce quick swapping and non-vital equipment onto a maritime platform while taking up a minimum internal volume?

## Key figures


| Item | Value | Source |
| --- | --- | --- |
| Length | 113.4 m | Introduction, p. 1 |
| Displacement | 2,984 tonnes | Introduction, p. 1 |
| Estimated cost | £156 million | Introduction, p. 1; Appendix E |
| Hull built from | 87 bulkheads drawn in AutoCAD, lofted in Fusion | Section 3, p. 18 |
| Module sizes | 2.5 m, 5 m and 7.5 m | Section 5.2, p. 70 |
| Maximum module weight tested | 30,000 kg (294,300 N) | Section 5.2, p. 70 |
| Mark IV hatch weight | 6,789 kg each | Figure 70, p. 68 |
| Mark IV bucket weight | 19,918.4 kg | Figure 71, p. 69 |
| Internal volume used | 2.9% maximum | Introduction, p. 1 |
| Requirements met | 54 of 80 (91% of Must) | Section 7.1 |

## How the design was developed

HMS Monarch is an updated version of the Leanda Class warship (38). She was designed in 2D using declassified documents and hand measurements. 87 individual bulkheads (horizontal slices of the hull) were produced using AutoCAD before being lofted together in Fusion to form a 3D model. The 3D model was then subjected to the distortion forces calculated in the Design Specification using FEA. These forces distorted the hull and showed that significant deformation of the top deck would occur, which would damage any integrated design interface. This modelling would be passed on to the Mark IV design process as the environmental context for the interface.

Finally, HMS Monarch was finished off with its modernisation program and the introduction of the top decks. She has updated power & propulsion systems, a new main gun, an enlarged hanger space and bridge.

<!-- report Figure 14 (design timeline), Figure 18 (2D bulkheads to 3D), Figure 19 (hull FEA). -->



## The Mark IV module interface


The Mark IV module interface is the integration of the results of the Mark III design cycle. The hatch, bucket and hatch locking systems have all been implemented and tested.

The below test results indicate the successful design of the Mark IV. It can withstand all requirements. The helicopter testing was not exhaustive but indicates extreme ruggedness. Due to time constraints, the design was not able to be tested on the full scale model of HMS Monarch. This forms part of the further work to be completed. Finally, a maximum stress test of 30,000 kg (294,300 N) was performed as per requirement SG2.2 modules must have a maximum weight of 30,000kg.

The Mark IV offers three size levels of modules, 2.5m, 5m and 7.5m. In line with the worst case scenario testing, priority was given to the largest available module size.

<p align = "center">
    <img src="images/Mark-IV-Interface.png" alt="Mark IV Interface" width="300">
    <br>
    <em>Figure 1: Mark IV deck mounter module interface showing the three tiered solution.
</p>


<!-- The Mark I to Mark III cycles are in docs/Appendix_C. Optionally add YOUR WORDS: a line per Mark on what failed and what you changed. -->

## Conclusions


In conclusion, the development of a viable design for HMS Monarch, a modular, multi-role warship, has been successfully achieved. Through rigorous modeling and analysis, including full-scale design simulation and Finite Element Analysis (FEA) of the hull, the project has laid a robust foundation for the vessel's capabilities.

The Mark IV module interface, characterized by its comprehensive yet simple design, enables HMS Monarch to seamlessly integrate highly complex modules onto its flight deck. This modular approach facilitates the addition and removal of mission-specific capabilities, empowering the vessel to fulfill diverse roles effectively. The achieved result meets 91 % of the critical requirements and fulfills 67 % of all specified requirements (see Appendix B).

## Future work

This project and its outcomes fulfill the requirements of the first phase of a ships design cycle by specifying the purpose of HMS Monarch, defining the hull, establishing the equipment required and completing the basic design and analysis using FEA. However, HMS Monarch is not completely prepared for the next stage in the process, the contract design.

1. Full Scale Ship Modelling.
2. Finishing the Interface Design by Adding a Passive Drainage System
3. Improving the Cost Estimation.

<!-- Add what you'd do now, with what you've learned since 2024. Could rebuild the weight/cost model or the hogging/sagging calculation in Python and link it here. -->

## What's in this repository

| Folder | Contents |
| --- | --- |
| `docs/` | Final Design Report and Appendices B–E (PDF) |
| `cad/` | Mark IV assembly, hull and hatch models; 3D-print files for the scale model modules |
| `data/` | Weight and cost calculation spreadsheet |
| `images/` | Renders and figures |

The full-detail ship model (`HMS Monarch v4.obj`) is too large for the repository and is attached to the [Releases](../../releases) page.

## Acknowledgements

This self-initiated project was sparked by my immersion in the Royal Navy and Defence Industry, offering a gateway to explore uncharted engineering territories and tap into my industry network.


## Licence

<!-- YOUR CHOICE: see UPLOAD_CHECKLIST.md step 4. -->
