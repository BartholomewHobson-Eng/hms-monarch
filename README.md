# HMS Monarch

**Designing a modular warship by introducing a deck interface for mission specific equipment.**

MEng Integrated Design Engineering final year project, University of Bath, 2023–24. Author: Bartholomew A. Hobson.

I've decided to publish my Thesis as my first activity on GitHub. HMS Monarch represents the backbone of the skills I learned while studying Integrated Design Engineering - skills which have been developed and progressed by a range of work and personal projects. By learning the basics of using Git through the uploading of my Thesis, I hope to build a repository of demonstrable skills that I may take forward in my professional and personal life as an engineer. 

<p align = "center">
    <img src="images/HMS-Monarch-Full-3D-Model.png" alt="HMS Monarch Full 3D model" width="700">
    <br>
    <em>Figure 1: HMS Monarch full 3D design in Fusion showing her updated top decks, enlarged hanger, new radar and forward weapon system.</em>
</p>

<p align = "center">
    <img src="images/Interface-On-Full-Model.png" alt="Interface On Full Model" width="500">
    <br>
    <em>Figure 2: HMS Monarch Mark IV module interfaces on her flight deck within the full 3D design.</em>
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

<p align = "center">
    <img src="images/Design-Process.png" alt="Design Process" width="700">
    <br>
    <em>Figure 3: The process of designing HMS Monarch as a timeline of events.</em>
</p>


## The Mark IV module interface


The Mark IV module interface is the integration of the results of the Mark III design cycle. The hatch, bucket and hatch locking systems have all been implemented and tested.

The below test results indicate the successful design of the Mark IV. It can withstand all requirements. The helicopter testing was not exhaustive but indicates extreme ruggedness. Due to time constraints, the design was not able to be tested on the full scale model of HMS Monarch. This forms part of the further work to be completed. Finally, a maximum stress test of 30,000 kg (294,300 N) was performed as per requirement SG2.2 modules must have a maximum weight of 30,000kg.

The Mark IV offers three size levels of modules, 2.5m, 5m and 7.5m. In line with the worst case scenario testing, priority was given to the largest available module size.

<p align = "center">
    <img src="images/Mark-IV-Interface.png" alt="Mark IV Interface" width="500">
    <br>
    <em>Figure 4: Mark IV deck-mounted module interface showing the three tiered solution.</em>
</p>

Defining the Mark IV module interface followed a double diamond development plan complimented by the TRIZ methodology of technical innovation. A full breakdown of the Mark I - III development can be found within the report. 

Mark I explored the relationship between a deck undergoing normal distortion and the interface, demonstrating how several features such as sharp corners and thin weld lines would likely fail under normal operating conditions. Mark II aimed at defining and focus testing improvements on the Mark I, including how to spread forces throughout the design by using supporting elements and introduced the 3 tiered hatch system. Mark III added the final details of the design before each individual element was integrated together and tested as the Mark IV. 

A full breakdown of the design development including their TRIZ contradiction statements and resolutions can be found in Section 4 within the main report and Appendix C. 

<p align = "center">
    <img src="images/Double-Diamond.png" alt="Double Diamond" width="500">
    <br>
    <em>Figure 5: Double Diamond development methodology used to develop the Mark IV Module Interface.</em>
</p>


## Conclusions


In conclusion, the development of a viable design for HMS Monarch, a modular, multi-role warship, has been successfully achieved. Through rigorous modeling and analysis, including full-scale design simulation and Finite Element Analysis (FEA) of the hull, the project has laid a robust foundation for the vessel's capabilities.

The Mark IV module interface, characterized by its comprehensive yet simple design, enables HMS Monarch to seamlessly integrate highly complex modules onto its flight deck. This modular approach facilitates the addition and removal of mission-specific capabilities, empowering the vessel to fulfill diverse roles effectively. The achieved result meets 91 % of the critical requirements and fulfills 67 % of all specified requirements (see Appendix B).

## Future work

This project and its outcomes fulfill the requirements of the first phase of a ships design cycle by specifying the purpose of HMS Monarch, defining the hull, establishing the equipment required and completing the basic design and analysis using FEA. However, HMS Monarch is not completely prepared for the next stage in the process, the contract design.

1. Full Scale Ship Modelling.
2. Finishing the Interface Design by Adding a Passive Drainage System
3. Improving the Cost Estimation.


Since beginning full time work as a Systems Design engineer, there are a number of additional work packages I would have sought to undertake - particularly as I have a better understanding of the customer needs. Primarily this would be to improve understanding around the integration implications for the "system-of-systems" on-board the vessel. With space at a premium, even 3% of internal volume being occupied by these modules will have impact on other systems within the vessel. Better understanding around whether the Mark IV could be retrofitted onto an existing vessel or whether it would need to be included within the design from the outset would have improved the business case. This could have begun to explore specific modules, their power and computational requirements as well, providing further detailing on how modules could bring further uses to maritime platforms. 


## Hull girder loads (analysis code)

[`analysis/hull_girder_loads.py`](analysis/hull_girder_loads.py) recalculates the hogging and sagging wave bending moments shown in the report (Figure 13) using the IACS UR S11 longitudinal strength formulae, and plots them along the length of the ship. A MATLAB version ([`hull_girder_loads.m`](analysis/hull_girder_loads.m)) gives the same result.

The results here differ from the report due to an error discovered within the original calculations. The report converted the bending moment into an FEA point load by adding up the area under the moment diagram, which gives kNm·m, not a force, so the 10,631,250 N load used in the original FEA was incorrect. This has been recalculated by treating the hull as a simple supported beam, where the peak moment M = PL/4, giving an equivalent midship load of P = 4M/L: about 5,555 kN for hogging and 6,969 kN for sagging. The original FEA therefore overestimated the load by roughly a factor of two, which is conservative - and can be identified as good practise. 

Being overly converservative with values of this nature is standard practise during Naval Architecture and Civil Engineering projects as it provides a greater safety factor during design. As HMS Monarch is a concept design only and methods of simplification were applied, it is reasonable to accept the previously calculated values.

The values below show the new calculated loads experienced by the hull. 

| Result | Value |
| --- | --- |
| Peak hogging moment | 157,496 kNm |
| Peak sagging moment | -197,561 kNm |
| Equivalent midship point load (hogging, P = 4M/L) | 5,555 kN |
| Equivalent midship point load (sagging, P = 4M/L) | 6,969 kN |

<p align="center">
  <img src="analysis/hull_girder_loads.png" alt="Hogging and sagging wave bending moments along HMS Monarch" width="700">
</p>

Run it with `python analysis/hull_girder_loads.py` (requires `numpy` and `matplotlib`).

## What's in this repository

| Folder | Contents |
| --- | --- |
| `docs/` | Final Design Report, Viva Presentation and Appendices A–E (PDF) |
| `cad/` | Full HMS Monarch STL (zipped), Mark IV assembly, hull and hatch models, 3D-print files for the scale model modules |
| `analysis/` | Hull girder bending moment calculation (Python and MATLAB) and its output plot |
| `data/` | Weight and cost calculation spreadsheet |
| `images/` | Renders and figures |

The full-detail ship model (`HMS Monarch v4`) is available as an STL file with a range of supporting files within the CAD folder. 

## Acknowledgements

This self-initiated project was sparked by my immersion in the Royal Navy and Defence Industry, offering a gateway to explore uncharted engineering territories and tap into my industry network.


## Licence

© 2024 Bartholomew Hobson. All rights reserved.

This repository is shared for viewing only. No permission is granted to copy, modify or redistribute its contents without written consent.


<p align = "center">
    <img src="images/HMS-Monarch-Decal.png" alt="HMS Monarch Decal" width="300">
    <br>
    <em>HMS Monarch Decal.</em>
</p>